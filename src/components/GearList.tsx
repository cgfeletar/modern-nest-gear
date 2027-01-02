import { useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { dragScroll } from '../lib/dragScroll';
import type { Gear, GearItem } from '../lib/gear';
import { addSaved, getSaved, MAX_SAVED, MAX_SHARE, noneSaved, readShared, removeSaved, say, shareHref, subscribe, takeOff, type View } from '../lib/saved';
import './GearList.css';

// The /list page: the visitor's own saved list, or one someone shared with them (after the # in the link).
// What's on screen is what gets shared, emailed or printed.

type Entry = GearItem & { id: string };
interface Props { categories: { href: string; name: string }[]; brand: { name: string; logo: string } }

const CARDS_PER_PAGE = 6;
// Rough printed heights in inches: a table's title and header row, each row, and what fits under the logo.
const TABLE_TOP = 0.95, TABLE_ROW = 0.47, PAGE_ROOM = 8.4;

/** Splits the list into printed pages up front, so every page can start with the logo. Browsers don't all repeat a header by themselves. */
function toPages<T extends { items: Entry[] }>(view: View, groups: T[]): { cards: Entry[]; tables: T[] }[] {
  if (view === 'cards') {
    const all = groups.flatMap((g) => g.items);
    return Array.from({ length: Math.ceil(all.length / CARDS_PER_PAGE) }, (_, i) => ({ cards: all.slice(i * CARDS_PER_PAGE, (i + 1) * CARDS_PER_PAGE), tables: [] }));
  }
  const pages: { cards: Entry[]; tables: T[] }[] = [];
  let used = Infinity;
  for (const g of groups) {
    const tall = TABLE_TOP + g.items.length * TABLE_ROW;
    if (used + tall > PAGE_ROOM) { pages.push({ cards: [], tables: [] }); used = 0; }
    pages[pages.length - 1].tables.push(g);
    used += tall;
  }
  return pages;
}

export default function GearList({ categories, brand }: Props) {
  const saved = useSyncExternalStore(subscribe, getSaved, noneSaved);
  const [gear, setGear] = useState<Gear | 'failed'>();
  const [shared, setShared] = useState<ReturnType<typeof readShared>>();
  const [only, setOnly] = useState('');
  const [picked, setPicked] = useState<View>();

  useEffect(() => {
    const read = () => {
      let next: ReturnType<typeof readShared>;
      try { next = readShared(location.hash); } catch { /* a mangled link opens their own list */ }
      setShared(next); setPicked(next?.view); setOnly('');
    };
    read();
    window.addEventListener('hashchange', read);
    fetch('/gear.json').then((r) => (r.ok ? r.json() : Promise.reject())).then(setGear).catch(() => setGear('failed'));
    return () => window.removeEventListener('hashchange', read);
  }, []);

  if (gear === 'failed') return <p role="alert">Your list didn't load. Check your connection and reload the page. Nothing you saved is lost.</p>;
  if (!gear) return <p className="muted">Getting your list…</p>;

  const ids = shared?.ids ?? saved;
  const all: Entry[] = ids.flatMap((id) => (gear.items[id] ? [{ ...gear.items[id], id }] : []));
  const missing = ids.filter((id) => !gear.items[id]);
  const cats = Object.keys(gear.cats).filter((c) => all.some((x) => x.cat === c));
  const cat = cats.includes(only) ? only : '';
  const items = cat ? all.filter((x) => x.cat === cat) : all;
  const groups = cats.filter((c) => !cat || c === cat).map((c) => ({ slug: c, items: items.filter((x) => x.cat === c) }));
  // Different kinds of gear have different specs, so they start as cards. One kind lines up best in a table.
  const view: View = picked ?? (groups.length === 1 && items.length > 1 ? 'table' : 'cards');

  const gone = missing.length > 0 && (
    <p className="small muted gl-screen">
      {missing.length === 1 ? "One item isn't on the site anymore, so it's not shown." : `${missing.length} items aren't on the site anymore, so they're not shown.`}
      {!shared && <> <button type="button" className="gl-link" onClick={() => removeSaved(missing)}>Clear {missing.length === 1 ? 'it' : 'them'}</button></>}
    </p>
  );

  if (all.length === 0) {
    return (
      <div className="card gl-empty">
        <p className="lede">{shared ? 'Nothing on this shared list is on the site anymore.' : 'Nothing here yet.'}</p>
        <p>Tap the heart next to anything you like, up to {MAX_SAVED} items. Then compare them here, send the list to someone, or save it as a PDF.</p>
        <div className="gl-chips">{categories.map((c) => <a key={c.href} className="chip" href={c.href}>{c.name}</a>)}</div>
        {gone}
      </div>
    );
  }

  // Long lists make links that apps cut off and PDFs nobody reads, so sending is for up to MAX_SHARE at a time.
  const tooMany = items.length > MAX_SHARE;
  const url = new URL(shareHref(items.map((x) => x.id), view), location.origin).toString();
  const share = async () => {
    if (navigator.share && matchMedia('(pointer: coarse)').matches) {
      try { await navigator.share({ title: 'My baby gear list', url }); return; } catch (e) { if ((e as Error).name === 'AbortError') return; }
    }
    try { await navigator.clipboard.writeText(url); say('Link copied. Paste it anywhere.'); } catch { window.prompt('Copy this link', url); }
  };
  // The email links to this site only. Amazon doesn't allow its affiliate links in email.
  const body = `Here's the baby gear I'm looking at:\r\n\r\n${items.map((x) => `- ${x.name}`).join('\r\n')}\r\n\r\nSpecs and list prices:\r\n${url}\r\n`;
  const mail = `mailto:?subject=${encodeURIComponent('My baby gear list')}&body=${encodeURIComponent(body)}`;
  const saveShared = () => {
    const left = addSaved(shared!.ids.filter((id) => gear.items[id]));
    history.replaceState(null, '', '/list');
    setShared(undefined); setPicked(undefined); setOnly('');
    say(left ? `Your list holds ${MAX_SAVED}, so ${left} didn't fit.` : 'Saved to your list.');
  };

  return (
    <div className="gl">
      {shared ? (
        <div className="gl-shared gl-screen">
          <p>This is a shared list. Save it to your own to change it.</p>
          <div className="gl-chips">
            <button type="button" className="btn gl-primary" onClick={saveShared}>Save to my list</button>
            {saved.length > 0 && <a className="btn btn-outline" href="/list" onClick={(e) => { e.preventDefault(); location.hash = ''; }}>See my own list</a>}
          </div>
        </div>
      ) : (
        <p className="small muted gl-screen gl-note">{saved.length} of {MAX_SAVED} saved, in this browser only. To open your list on another device, send yourself the link.</p>
      )}

      <div className="gl-bar gl-screen">
        {cats.length > 1 && (
          <select className="gl-select" aria-label="Show" value={cat} onChange={(e) => setOnly(e.target.value)}>
            <option value="">All ({all.length})</option>
            {cats.map((c) => <option key={c} value={c}>{gear.cats[c].name} ({all.filter((x) => x.cat === c).length})</option>)}
          </select>
        )}
        <div className="gl-chips" role="group" aria-label="Layout">
          {(['cards', 'table'] as const).map((v) => <button key={v} type="button" className="chip" aria-pressed={view === v} onClick={() => setPicked(v)}>{v === 'cards' ? 'Cards' : 'Table'}</button>)}
        </div>
        {!tooMany && (
          <div className="gl-chips gl-send">
            <button type="button" className="btn gl-primary" onClick={share} data-track="share_list">Share link</button>
            <a className="btn btn-outline" href={mail} data-track="email_list">Email it</a>
            <button type="button" className="btn btn-outline" onClick={() => window.print()} data-track="print_list">Print or save as PDF</button>
          </div>
        )}
        {tooMany && <p className="small muted gl-many">You can share, email or print up to {MAX_SHARE} at a time, and {items.length} are showing. {cats.length > 1 && !cat ? 'Pick one kind of gear from the menu to send just that.' : `Take ${items.length - MAX_SHARE} off to send this list.`}</p>}
      </div>

      {toPages(view, groups).map((page, i, pages) => (
        <div className="gl-page" key={i}>
          <div className="print-head" aria-hidden="true"><img src={brand.logo} alt="" width={53} height={53} />{brand.name}<span>My baby gear list{pages.length > 1 && `, page ${i + 1} of ${pages.length}`}</span></div>
          {page.cards.length > 0 && <ul className="gl-cards" role="list">{page.cards.map((x) => <Card key={x.id} x={x} gear={gear} own={!shared} />)}</ul>}
          {page.tables.map((g) => <Table key={g.slug} slug={g.slug} items={g.items} gear={gear} own={!shared} />)}
        </div>
      ))}

      <p className="small muted gl-foot">List prices are the regular US price on the date shown, not a store's price today. A dash means we haven't found that number yet. Your product's own label and manual always win.<span className="gl-print"> Printed from modernnestgear.com on {new Date().toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}.</span></p>
      {gone}
      {!shared && <p className="gl-screen gl-note"><button type="button" className="gl-link" onClick={() => { if (window.confirm('Take everything off your list?')) removeSaved(saved); }}>Clear my list</button></p>}
    </div>
  );
}

function Flags({ x }: { x: Entry }) {
  return <>{x.old && <span className="badge">{x.old}</span>}{x.recall && <a className="badge badge-alert" href={`/${x.id}`}>Open recall</a>}</>;
}
function Price({ x }: { x: Entry }) {
  return x.price ? <span className="gl-price num"><b>{x.price}</b><span>{x.priceOn}</span></span> : <span className="gl-price muted"><b>–</b></span>;
}
function Value({ x, k, gear }: { x: Entry; k: string; gear: Gear }) {
  const v = x.specs[k], unit = gear.cats[x.cat].fields[k].unit;
  return v === undefined ? <span className="muted">–</span> : <>{v}{unit && <span className="unit">{unit}</span>}</>;
}
function Remove({ x }: { x: Entry }) {
  return <button type="button" className="gl-link gl-remove gl-screen" aria-label={`Remove ${x.name}`} onClick={() => takeOff(x.id, x.name)}>Remove</button>;
}
function Buy({ x }: { x: Entry }) {
  return x.buy
    ? <a className="btn" href={x.buy.url} rel="sponsored noopener" target="_blank" data-track="check_price" aria-label={`See ${x.name} at ${x.buy.name}`}>See at {x.buy.name}</a>
    : <a className="btn btn-outline" href={`/${x.id}`}>{x.recall ? 'See recall' : 'See specs'}</a>;
}

function Card({ x, gear, own }: { x: Entry; gear: Gear; own: boolean }) {
  return (
    <li className="card gl-card">
      <div className="gl-top">
        {x.icon && <img src={x.icon} alt="" width={40} height={40} />}
        <div className="gl-name"><a href={`/${x.id}`}>{x.name}</a><span className="small muted">{x.type} <Flags x={x} /></span></div>
        <Price x={x} />
      </div>
      <dl className="num">{gear.cats[x.cat].sets[x.set].map((k) => <div key={k}><dt>{gear.cats[x.cat].fields[k].label}</dt><dd><Value x={x} k={k} gear={gear} /></dd></div>)}</dl>
      <div className="gl-act gl-screen"><Buy x={x} />{own && <Remove x={x} />}</div>
    </li>
  );
}

function Table({ slug, items, gear, own }: { slug: string; items: Entry[]; gear: Gear; own: boolean }) {
  const { name, fields, sets } = gear.cats[slug];
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => dragScroll(box.current!), []);
  const keys = sets[items.every((x) => x.set === items[0].set) ? items[0].set : 'default'];
  return (
    <section>
      <h2 id={`t-${slug}`}>{name}</h2>
      <div className="card gl-scroll" ref={box} role="region" aria-labelledby={`t-${slug}`} tabIndex={0}>
        <table className="num">
          <thead><tr><th scope="col">Name</th><th scope="col">List price</th>{keys.map((k) => <th key={k} scope="col">{fields[k].short}</th>)}<th scope="col" className="gl-screen"><span className="visually-hidden">Where to buy</span></th></tr></thead>
          <tbody>
            {items.map((x) => (
              <tr key={x.id}>
                <th scope="row"><a href={`/${x.id}`}>{x.name}</a><span className="small muted">{x.type} <Flags x={x} /></span>{own && <Remove x={x} />}</th>
                <td><Price x={x} /></td>
                {keys.map((k) => <td key={k}><Value x={x} k={k} gear={gear} /></td>)}
                <td className="gl-screen"><Buy x={x} /></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
