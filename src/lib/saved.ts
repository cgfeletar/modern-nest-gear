// The visitor's saved list. It lives in their own browser (localStorage) and is never sent to us.
// Runs in the browser only. Items are "<category>/<slug>", the product URL without its first slash.

const KEY = 'mng-list';
export const MAX_SAVED = 30;
/** The most one link, email or printout carries. Twelve cards print on two pages, and a table of twelve fits on one. */
export const MAX_SHARE = 12;
export type View = 'cards' | 'table';

const isId = (x: unknown): x is string => typeof x === 'string' && /^[a-z0-9-]+\/[a-z0-9-]+$/.test(x);
const clean = (list: unknown, max = MAX_SAVED): string[] => (Array.isArray(list) ? [...new Set(list.filter(isId))].slice(0, max) : []);

const EMPTY: string[] = [];
let list: string[] | undefined;
const listeners = new Set<() => void>();

// Private windows and some settings block storage, so every call is wrapped. The list then lasts until they leave the page.
function load(): string[] {
  try { return clean(JSON.parse(localStorage.getItem(KEY) ?? '[]')); } catch { return []; }
}
export const getSaved = () => (list ??= load());
export const noneSaved = () => EMPTY;

function set(next: string[]) {
  list = next;
  let kept = true;
  try { if (next.length) localStorage.setItem(KEY, JSON.stringify(next)); else localStorage.removeItem(KEY); } catch { kept = false; }
  listeners.forEach((f) => f());
  return kept;
}
export function subscribe(f: () => void) { listeners.add(f); return () => { listeners.delete(f); }; }
if (typeof window !== 'undefined') {
  // Another tab changed it, or the browser brought this page back from its cache.
  const refresh = () => { list = load(); listeners.forEach((f) => f()); };
  window.addEventListener('storage', (e) => { if (e.key === KEY || e.key === null) refresh(); });
  window.addEventListener('pageshow', (e) => { if (e.persisted) refresh(); });
}

/** Shows a short message at the bottom of the page (the toast in SavedList.astro), with a link to the list or one button. */
export interface Action { label: string; run: () => void }
export interface Message { text: string; link: boolean; action?: Action }
export const say = (text: string, link = false, action?: Action) => window.dispatchEvent(new CustomEvent<Message>('mng:say', { detail: { text, link, action } }));

/** Takes one off the list, with a way back that puts it where it was. */
export function takeOff(id: string, name: string) {
  const at = getSaved().indexOf(id);
  if (at < 0) return;
  set(getSaved().filter((x) => x !== id));
  say(`Took ${name} off your list.`, false, {
    label: 'Undo',
    run: () => {
      const now = getSaved();
      if (now.includes(id)) return;
      if (now.length >= MAX_SAVED) return say(`Your list is full at ${MAX_SAVED}. Take one off to make room.`, true);
      set([...now.slice(0, at), id, ...now.slice(at)]);
      say(`${name} is back on your list.`);
    },
  });
}

/** `next` swaps the link to the list for a button, like the table's "Compare your 2 hearts". */
export function toggleSaved(id: string, name: string, next?: Action) {
  const now = getSaved();
  if (now.includes(id)) return takeOff(id, name);
  if (now.length >= MAX_SAVED) return say(`Your list is full at ${MAX_SAVED}. Take one off to make room.`, true);
  const kept = set([...now, id]);
  say(kept ? `Saved ${name}.` : `Saved ${name}, but this browser won't keep it after you leave.`, true, next);
}
export const removeSaved = (ids: string[]) => { set(getSaved().filter((x) => !ids.includes(x))); };

/** Adds a shared list to their own. Returns how many didn't fit. */
export function addSaved(ids: string[]) {
  const all = [...new Set([...getSaved(), ...ids.filter(isId)])];
  set(all.slice(0, MAX_SAVED));
  return Math.max(0, all.length - MAX_SAVED);
}

// A shared list travels after the # in the link, which browsers never send to a server.
export const shareHref = (ids: string[], view: View) => `/list#${view}=${ids.join('~')}`;
export function readShared(hash: string): { ids: string[]; view: View } | undefined {
  const m = decodeURIComponent(hash).match(/^#(cards|table)=(.+)$/);
  const ids = m ? clean(m[2].split('~'), MAX_SHARE) : [];
  return m && ids.length ? { ids, view: m[1] as View } : undefined;
}
