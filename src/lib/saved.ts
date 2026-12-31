// The visitor's saved list. It lives in their own browser (localStorage) and is never sent to us.
// Runs in the browser only. Items are "<category>/<slug>", the product URL without its first slash.

const KEY = 'mng-list';
/** Twelve cards print on two pages, and a table of twelve fits on one. */
export const MAX_SAVED = 12;
export type View = 'cards' | 'table';

const isId = (x: unknown): x is string => typeof x === 'string' && /^[a-z0-9-]+\/[a-z0-9-]+$/.test(x);
const clean = (list: unknown): string[] => (Array.isArray(list) ? [...new Set(list.filter(isId))].slice(0, MAX_SAVED) : []);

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

/** Shows a short message at the bottom of the page (the toast in Base.astro). */
export const say = (text: string, link = false) => window.dispatchEvent(new CustomEvent('mng:say', { detail: { text, link } }));

export function toggleSaved(id: string, name: string) {
  const now = getSaved();
  if (now.includes(id)) { set(now.filter((x) => x !== id)); return say(`Took ${name} off your list.`); }
  if (now.length >= MAX_SAVED) return say(`Your list is full at ${MAX_SAVED}. Take one off to make room.`, true);
  const kept = set([...now, id]);
  say(kept ? `Saved ${name}.` : `Saved ${name}, but this browser won't keep it after you leave.`, true);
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
  const ids = m ? clean(m[2].split('~')) : [];
  return m && ids.length ? { ids, view: m[1] as View } : undefined;
}
