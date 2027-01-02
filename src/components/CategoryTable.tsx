import { useEffect, useMemo, useRef, useState, useSyncExternalStore, type CSSProperties } from 'react';
import { dragScroll } from '../lib/dragScroll';
import { getSaved, noneSaved, subscribe, toggleSaved, type Action } from '../lib/saved';
import './CategoryTable.css';

// The sortable, filterable spec table on each category page. Rendered on the
// server first (so every row is in the HTML), then made interactive.
// Every column has a filter: ranges for numbers, a space to fit in for sizes,
// yes/no for features, and a word search for text specs.

type Kind = 'number' | 'range' | 'dims' | 'bool' | 'text';
type Raw = number | boolean | string | number[];
type Answer = 'yes' | 'no' | 'unknown';

export interface Column {
  key: string; label: string; unit?: string; kind: Kind; dims?: string;
  /** The sides come longest first, and the filter tries the size every way round. */
  anyWay?: boolean;
  /** Blank for most products here, so it starts hidden. */
  sparse?: boolean;
  /** A limit from the maker: never cut short. */
  limit?: boolean;
  /** Holds long sentences, so it gets a wider column. */
  wide?: boolean;
}
export interface Row {
  href: string;
  name: string;
  subtype: string;
  recall: boolean;
  cells: Record<string, { text: string; sort?: number | string; raw: Raw }>;
  matches: Record<string, Answer>;
  /** Columns that don't apply to this kind of product, so a blank there is a no, not an unknown. */
  na: string[];
  buy?: { name: string; url: string };
  /** Set when there's a newer version or it's discontinued. */
  old?: string;
}
/** `specs` are the columns to tint while the filter is on. */
export interface FilterDef { id: string; label: string; specs: string[] }
export interface SortDef { spec: string; dir: 'asc' | 'desc'; label: string }
interface Props {
  noun: string;
  columns: Column[];
  /** Columns kept on the phone cards, in order. The rest only show there while filtered or sorted on. */
  cardSpecs: string[];
  /** Already in the order the table opens in. */
  rows: Row[];
  filters: FilterDef[];
  /** The phone "Sort by" menu. */
  sorts: SortDef[];
}

// One value per filter field. Empty string means "not set".
type FieldState = Record<string, string>;

/** Filters shown before "More filters". */
const TOP_FILTERS = 8;

const num = (s: string) => (s.trim() === '' || Number.isNaN(Number(s)) ? undefined : Number(s));
const words = (s: string) => s.toLowerCase().split(/\s+/).filter(Boolean);
const dimNames = (c: Column) => (c.dims ?? 'L × W × H').split('×').map((s) => s.trim());

function passes(col: Column, row: Row, f: FieldState): Answer {
  if (Object.values(f).every((v) => v === '')) return 'yes';
  const raw = row.cells[col.key]?.raw;
  if (raw === undefined) return row.na.includes(col.key) ? 'no' : 'unknown';
  const yes = (ok: boolean): Answer => (ok ? 'yes' : 'no');
  switch (col.kind) {
    case 'number':
    case 'range': {
      const v = Array.isArray(raw) ? raw : [raw as number, raw as number];
      const min = num(f.min ?? ''), max = num(f.max ?? '');
      return yes((min === undefined || v[1] >= min) && (max === undefined || v[0] <= max));
    }
    case 'dims': {
      const v = raw as number[];
      const space = v.map((_, i) => num(f[`d${i}`] ?? '') ?? Infinity);
      // Longest side against longest side, and so on: that's the same as trying it every way round.
      if (col.anyWay) space.sort((a, b) => (a === b ? 0 : b - a));
      return yes(v.every((x, i) => x <= space[i]));
    }
    case 'bool':
      return yes(!f.is || String(raw) === f.is);
    case 'text': {
      const hay = String(raw).toLowerCase();
      return yes(words(f.q ?? '').every((w) => hay.includes(w)));
    }
  }
}

export default function CategoryTable({ noun, columns, cardSpecs, rows, filters, sorts }: Props) {
  const one = noun.replace(/s$/, '');
  const cardOrder = (key: string) => { const i = cardSpecs.indexOf(key); return i < 0 ? cardSpecs.length : i; };
  const saved = useSyncExternalStore(subscribe, getSaved, noneSaved);
  const [active, setActive] = useState<string[]>([]);
  const [fields, setFields] = useState<Record<string, FieldState>>({});
  const [nameQ, setNameQ] = useState('');
  const [types, setTypes] = useState<string[]>([]);
  const [open, setOpen] = useState(false);
  const [moreFilters, setMoreFilters] = useState(false);
  const [showUnknown, setShowUnknown] = useState(false);
  const [allCols, setAllCols] = useState(false);
  // "Just my hearts" shrinks the table to the products they've saved here, to compare a few side by side.
  const [mine, setMine] = useState(false);
  const heartsChip = useRef<HTMLButtonElement>(null);
  const hearted = useMemo(() => rows.filter((r) => saved.includes(r.href.slice(1))), [rows, saved]);
  const pool = mine ? hearted : rows;
  const [sort, setSort] = useState<{ key: string; dir: 'asc' | 'desc' } | null>(null);

  const subtypes = useMemo(() => [...new Set(rows.map((r) => r.subtype))].sort(), [rows]);
  const isSet = (key: string) => Object.values(fields[key] ?? {}).some((v) => v !== '');
  const panelCount = columns.filter((c) => isSet(c.key)).length + (nameQ.trim() ? 1 : 0) + (types.length ? 1 : 0);
  const anyActive = active.length > 0 || panelCount > 0;

  const tinted = new Set([...filters.filter((f) => active.includes(f.id)).flatMap((f) => f.specs), ...columns.filter((c) => isSet(c.key)).map((c) => c.key)]);
  // Columns being filtered on sit right after the name, so nobody has to scroll to see why a row is there.
  const cols = [...columns.filter((c) => tinted.has(c.key)), ...columns.filter((c) => !tinted.has(c.key))];
  // With only hearts showing, a column hides when it's blank for all of them, and shows if even one has it.
  const isBlank = (c: Column) => (mine && hearted.length > 0 ? hearted.every((r) => !r.cells[c.key]) : !!c.sparse);
  const isHidden = (c: Column) => !allCols && isBlank(c) && !tinted.has(c.key) && sort?.key !== c.key;
  const sparseCount = columns.filter(isBlank).length;

  const { matched, unknown } = useMemo(() => {
    const matched: Row[] = [], unknown: Row[] = [];
    for (const r of pool) {
      if (types.length > 0 && !types.includes(r.subtype)) continue;
      if (!words(nameQ).every((w) => r.name.toLowerCase().includes(w))) continue;
      const answers = [...active.map((id) => r.matches[id]), ...columns.map((c) => passes(c, r, fields[c.key] ?? {}))];
      if (answers.includes('no')) continue;
      (answers.includes('unknown') ? unknown : matched).push(r);
    }
    if (!sort) return { matched, unknown };
    const by = (a: Row, b: Row) => {
      const av = sort.key === 'name' ? a.name : a.cells[sort.key]?.sort;
      const bv = sort.key === 'name' ? b.name : b.cells[sort.key]?.sort;
      if (av === undefined || bv === undefined) return Number(av === undefined) - Number(bv === undefined);
      const c = typeof av === 'number' && typeof bv === 'number' ? av - bv : String(av).localeCompare(String(bv));
      return sort.dir === 'asc' ? c : -c;
    };
    return { matched: matched.sort(by), unknown: unknown.sort(by) };
  }, [pool, columns, active, fields, nameQ, types, sort]);
  const shown = showUnknown ? [...matched, ...unknown] : matched;
  // Same rule as the head-to-head pages: numbers, sizes and yes/no. Brands rarely word written specs the same way.
  const differs = new Set(mine ? columns.filter((c) => c.kind !== 'text' && new Set(shown.flatMap((r) => r.cells[c.key]?.text ?? [])).size > 1).map((c) => c.key) : []);

  // The data's own range, shown as placeholder text so people know what's sensible.
  const extent = useMemo(() => {
    const out: Record<string, number[][]> = {};
    for (const c of columns) {
      if (c.kind !== 'number' && c.kind !== 'range' && c.kind !== 'dims') continue;
      const vals = rows.map((r) => r.cells[c.key]?.raw).filter((v) => v !== undefined) as (number | number[])[];
      const width = c.kind === 'dims' ? dimNames(c).length : 1;
      out[c.key] = Array.from({ length: width }, (_, i) => {
        const xs = vals.flatMap((v) => (Array.isArray(v) ? (c.kind === 'dims' ? [v[i]] : v) : [v]));
        return xs.length ? [Math.min(...xs), Math.max(...xs)] : [];
      });
    }
    return out;
  }, [rows, columns]);

  // The column labels stay at the top of the screen while the table scrolls under them. The table scrolls
  // sideways in its own box, where position: sticky can't reach the page, so this is a copy of the header row
  // that follows the real one's widths and sideways scroll.
  const wrap = useRef<HTMLDivElement>(null);
  const scroller = useRef<HTMLDivElement>(null);
  const pin = useRef<HTMLDivElement>(null);
  const [stuck, setStuck] = useState(false);
  const [widths, setWidths] = useState<{ box: number; table: number; cols: number[] }>();
  useEffect(() => {
    const box = scroller.current!;
    const table = box.querySelector('table')!;
    const measure = () => setWidths({
      box: box.clientWidth,
      table: table.getBoundingClientRect().width,
      cols: [...table.querySelectorAll<HTMLElement>('thead th')].map((th) => th.getBoundingClientRect().width),
    });
    const onScroll = () => setStuck(wrap.current!.getBoundingClientRect().top < 0);
    const watch = new ResizeObserver(measure);
    watch.observe(box);
    watch.observe(table);
    table.querySelectorAll('thead th').forEach((th) => watch.observe(th));
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
    return () => { watch.disconnect(); window.removeEventListener('scroll', onScroll); };
  }, []);
  const syncPin = () => { if (pin.current && scroller.current) pin.current.scrollLeft = scroller.current.scrollLeft; };
  useEffect(syncPin, [widths, stuck]);
  useEffect(() => dragScroll(scroller.current!, pin.current), []);
  // Start from the left again when a filter moves its column to the front.
  const lead = [...tinted].join();
  useEffect(() => { if (lead) scroller.current?.scrollTo({ left: 0 }); }, [lead]);

  // Their filters step aside while only hearts show, so the count on the button is what they get, and come back after.
  const filtersWere = useRef<() => void>(undefined);
  const showMine = () => {
    if (mine) return;
    const was = { active, fields, nameQ, types, showUnknown };
    filtersWere.current = () => { setActive(was.active); setFields(was.fields); setNameQ(was.nameQ); setTypes(was.types); setShowUnknown(was.showUnknown); };
    clearAll(); setMine(true); setAllCols(false); setOpen(false);
    scroller.current?.scrollTo({ left: 0 });
  };
  const showAll = () => { setMine(false); setAllCols(false); filtersWere.current?.(); heartsChip.current?.focus({ preventScroll: true }); };
  // Taking off a heart removes its row, and the keyboard's place with it. Put that back on the button.
  useEffect(() => { if (mine && document.activeElement === document.body) heartsChip.current?.focus({ preventScroll: true }); }, [mine, hearted.length]);
  // The second heart is when there's something to compare.
  const nudge = (r: Row): Action | undefined => (!mine && hearted.length === 1 && !saved.includes(r.href.slice(1))
    ? { label: 'Compare your 2 hearts', run: () => { showMineNow.current(); document.getElementById('ct-results')?.scrollIntoView({ block: 'start' }); } } : undefined);
  const showMineNow = useRef(showMine);
  useEffect(() => { showMineNow.current = showMine; });

  const toggle = (id: string) => setActive((a) => (a.includes(id) ? a.filter((x) => x !== id) : [...a, id]));
  const toggleType = (t: string) => setTypes((a) => (a.includes(t) ? a.filter((x) => x !== t) : [...a, t]));
  const setField = (key: string, part: string, value: string) => setFields((f) => ({ ...f, [key]: { ...(f[key] ?? {}), [part]: value } }));
  const clearAll = () => { setActive([]); setFields({}); setNameQ(''); setTypes([]); setShowUnknown(false); };
  const sortBy = (key: string) => setSort((s) => (s?.key === key ? { key, dir: s.dir === 'asc' ? 'desc' : 'asc' } : { key, dir: 'asc' }));
  const fmt = (n: number | undefined) => (n === undefined ? '' : String(Math.round(n * 100) / 100));
  const dimWord: Record<string, string> = { L: 'length', W: 'width', H: 'height', D: 'depth' };

  // The panel opens with the filters most people want: name, type, price and the specs on the phone cards.
  const top = ['priceUsd', ...cardSpecs].slice(0, TOP_FILTERS - (subtypes.length > 1 ? 2 : 1));
  const topCols = top.map((k) => columns.find((c) => c.key === k)).filter((c) => c !== undefined);
  const restCols = columns.filter((c) => !topCols.includes(c));
  const panelCols = [...topCols, ...restCols.filter((c) => moreFilters || isSet(c.key))];

  const sortValue = sort ? `${sort.key}:${sort.dir}` : '';
  const headRow = (copy: boolean) => (
    <tr>
      {[{ key: 'name', label: 'Name' } as Column, ...cols].map((c) => (
        <th
          key={c.key}
          scope={copy ? undefined : 'col'}
          className={[c.kind === 'text' ? 'ct-text' : '', c.wide ? 'ct-wide' : '', c.key !== 'name' && isHidden(c) ? 'ct-off' : ''].filter(Boolean).join(' ') || undefined}
          aria-sort={copy ? undefined : sort?.key === c.key ? (sort.dir === 'asc' ? 'ascending' : 'descending') : 'none'}
        >
          <button type="button" tabIndex={copy ? -1 : undefined} onClick={() => sortBy(c.key)}>{c.label}{!copy && differs.has(c.key) && <span className="visually-hidden"> (differs)</span>}{sort?.key === c.key && <Arrow dir={sort.dir} />}</button>
        </th>
      ))}
      <th scope={copy ? undefined : 'col'}>{!copy && <span className="visually-hidden">Where to buy</span>}</th>
    </tr>
  );

  return (
    <div className="ct">
      <div className="ct-filters" role="group" aria-label={`Filter ${noun}`}>
        <div className="ct-quick">
          <span className="ct-filter-label">Quick filters</span>
          {(hearted.length > 0 || mine) && (
            <button ref={heartsChip} type="button" className="chip ct-mine" aria-pressed={mine} data-track="just_my_hearts" onClick={mine ? showAll : showMine}>
              <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><use href="#heart" /></svg>
              Just my hearts ({hearted.length})
            </button>
          )}
          {filters.map((f) => (
            <button key={f.id} type="button" className="chip" aria-pressed={active.includes(f.id)} onClick={() => toggle(f.id)}>
              {active.includes(f.id) && <span aria-hidden="true">✓</span>}
              {f.label}
            </button>
          ))}
        </div>
        <select className="ct-sort" aria-label={`Sort ${noun}`} value={sorts.some((s) => `${s.spec}:${s.dir}` === sortValue) ? sortValue : ''} onChange={(e) => {
          const [key, dir] = e.target.value.split(':');
          setSort(key ? { key, dir: dir as 'asc' | 'desc' } : null);
        }}>
          <option value="">Sort by</option>
          {sorts.map((s) => <option key={`${s.spec}:${s.dir}`} value={`${s.spec}:${s.dir}`}>{s.label}</option>)}
        </select>
        <button type="button" className="chip ct-more" aria-expanded={open} aria-controls="ct-panel" onClick={() => setOpen((o) => !o)}>
          {open ? 'Hide filters' : 'All filters'}{panelCount > 0 && <span className="ct-badge">{panelCount}</span>}
        </button>
      </div>

      {open && (
        <div id="ct-panel" className="ct-panel" role="group" aria-label="Filter by any column">
          <div className="ct-field">
            <label className="ct-field-label" htmlFor="ct-name">Name</label>
            <input id="ct-name" className="ct-input" type="search" placeholder="Brand or model" value={nameQ} onChange={(e) => setNameQ(e.target.value)} />
          </div>
          {subtypes.length > 1 && (
            <fieldset className="ct-field">
              <legend className="ct-field-label">Type</legend>
              <div className="ct-types">
                {subtypes.map((t) => (
                  <button key={t} type="button" className="chip chip-sm" aria-pressed={types.includes(t)} onClick={() => toggleType(t)}>{t}</button>
                ))}
              </div>
            </fieldset>
          )}
          {panelCols.map((c) => {
            const f = fields[c.key] ?? {};
            const id = `ct-${c.key}`;
            if (c.kind === 'bool') {
              return (
                <div className="ct-field" key={c.key}>
                  <label className="ct-field-label" htmlFor={id}>{c.label}</label>
                  <select id={id} className="ct-input" value={f.is ?? ''} onChange={(e) => setField(c.key, 'is', e.target.value)}>
                    <option value="">Any</option>
                    <option value="true">Yes</option>
                    <option value="false">No</option>
                  </select>
                </div>
              );
            }
            if (c.kind === 'text') {
              return (
                <div className="ct-field" key={c.key}>
                  <label className="ct-field-label" htmlFor={id}>{c.label}</label>
                  <input id={id} className="ct-input" type="search" placeholder="Contains…" value={f.q ?? ''} onChange={(e) => setField(c.key, 'q', e.target.value)} />
                </div>
              );
            }
            if (c.kind === 'dims') {
              const names = dimNames(c);
              return (
                <fieldset className="ct-field ct-field-wide" key={c.key}>
                  <legend className="ct-field-label">{c.anyWay ? `${c.label}, fits in a space of` : `${c.label}, at most`}{c.unit && ` (${c.unit})`}</legend>
                  <div className="ct-pair">
                    {names.map((n, i) => (
                      <label key={n} className="ct-sub">
                        <span>{n}</span>
                        <input className="ct-input" type="number" inputMode="decimal" min="0" step="any" aria-label={c.anyWay ? `Space ${dimWord[n] ?? n}` : `Max ${c.label.toLowerCase()} ${dimWord[n] ?? n}`} placeholder={fmt(extent[c.key]?.[i]?.[1])} value={f[`d${i}`] ?? ''} onChange={(e) => setField(c.key, `d${i}`, e.target.value)} />
                      </label>
                    ))}
                  </div>
                  {c.anyWay && <span className="ct-help">Measure your trunk or closet. We check it lying down and standing up.</span>}
                </fieldset>
              );
            }
            const [lo, hi] = extent[c.key]?.[0] ?? [];
            return (
              <fieldset className="ct-field" key={c.key}>
                <legend className="ct-field-label">{c.label}{c.unit && ` (${c.unit})`}</legend>
                <div className="ct-pair">
                  <input className="ct-input" type="number" inputMode="decimal" step="any" aria-label={`${c.label} at least`} placeholder={lo !== undefined ? fmt(lo) : 'Min'} value={f.min ?? ''} onChange={(e) => setField(c.key, 'min', e.target.value)} />
                  <span aria-hidden="true" className="muted">to</span>
                  <input className="ct-input" type="number" inputMode="decimal" step="any" aria-label={`${c.label} at most`} placeholder={hi !== undefined ? fmt(hi) : 'Max'} value={f.max ?? ''} onChange={(e) => setField(c.key, 'max', e.target.value)} />
                </div>
              </fieldset>
            );
          })}
          <div className="ct-panel-foot">
            {restCols.length > 0 && (
              <button type="button" className="btn btn-outline" aria-expanded={moreFilters} onClick={() => setMoreFilters((m) => !m)}>
                {moreFilters ? 'Fewer filters' : `${restCols.length} more filters`}
              </button>
            )}
            <button type="button" className="btn btn-outline ct-show" onClick={() => { setOpen(false); document.getElementById('ct-results')?.scrollIntoView({ block: 'start' }); }}>
              Show {shown.length} {noun}
            </button>
          </div>
        </div>
      )}

      <div className="ct-status">
        <div className="ct-count">
          <span aria-live="polite">{anyActive ? `${matched.length} of ${pool.length} match${unknown.length > 0 ? `, ${unknown.length} unknown` : ''}` : mine ? `Your ${hearted.length} ${hearted.length === 1 ? one : noun}` : `${rows.length} ${noun}`}</span>
          {anyActive && unknown.length > 0 && (
            <button type="button" className="ct-clear" onClick={() => setShowUnknown((s) => !s)}>{showUnknown ? 'Hide unknowns' : 'Show unknowns'}</button>
          )}
          {anyActive && <button type="button" className="ct-clear" onClick={clearAll}>Clear{mine && ' filters'}</button>}
          {mine && <button type="button" className="ct-clear" onClick={showAll}>Show all {rows.length} {noun}</button>}
        </div>
        <p className="small muted ct-stats-note">{allCols || sparseCount === 0 ? `All ${columns.length} stats.` : `${cols.filter((c) => !isHidden(c)).length} of ${columns.length} stats. The rest are blank for ${mine && hearted.length > 0 ? 'all of these' : `most ${noun}`}.`} Drag or scroll sideways to see more; the names stay put.</p>
        {sparseCount > 0 && <button type="button" className="chip ct-all-stats" onClick={() => setAllCols((a) => !a)}>{allCols ? (mine ? 'Hide blank stats' : 'Hide mostly blank stats') : `Show all ${columns.length} stats`}</button>}
      </div>
      <div className="ct-wrap" ref={wrap} id="ct-results">
        {/* Clicks here sort too, but the real header row is the one for keyboards and screen readers. */}
        <div className="ct-pin" aria-hidden="true" data-stuck={stuck || undefined}>
          <div className="ct-pin-in" ref={pin} style={{ width: widths?.box }}>
            <table className="ct-table" style={{ width: widths?.table, tableLayout: 'fixed' }}>
              <colgroup>{widths?.cols.map((w, i) => (w > 0 ? <col key={i} style={{ width: w }} /> : null))}</colgroup>
              <thead>{headRow(true)}</thead>
            </table>
          </div>
        </div>
        <div className="card ct-scroll" ref={scroller} onScroll={syncPin}>
          <table className="ct-table">
            <caption className="visually-hidden">All {noun}, sortable by each column</caption>
            <thead>{headRow(false)}</thead>
            <tbody>
              {shown.map((r) => (
                <tr key={r.href}>
                  <th scope="row" className="ct-name">
                    <div className="ct-name-in">
                      <Heart id={r.href.slice(1)} name={r.name} on={saved.includes(r.href.slice(1))} next={nudge(r)} />
                      <div>
                        <a href={r.href}>{r.name}</a>
                        <span className="ct-sub-type">{r.subtype}{r.old && <span className="badge">{r.old}</span>}{r.recall && <span className="badge badge-alert">Recall</span>}</span>
                      </div>
                    </div>
                  </th>
                  {cols.map((c) => {
                    const cell = r.cells[c.key];
                    const onCard = cardSpecs.includes(c.key) || tinted.has(c.key) || sort?.key === c.key;
                    return (
                      <td key={c.key} data-label={c.label} style={{ '--card-order': cardOrder(c.key) } as CSSProperties} className={[onCard ? '' : 'ct-extra', isHidden(c) ? 'ct-off' : '', c.kind === 'text' ? 'ct-text' : '', c.wide ? 'ct-wide' : '', (mine ? differs : tinted).has(c.key) && cell ? 'ct-match' : '', c.key === 'priceUsd' && cell ? 'ct-price' : ''].filter(Boolean).join(' ') || undefined}>
                        {cell ? (
                          <span className={c.kind === 'text' && !c.limit ? 'ct-clamp' : undefined} title={c.kind === 'text' && !c.limit && cell.text.length > 40 ? cell.text : undefined}>
                            {cell.text}
                            {c.unit && c.kind !== 'bool' && <span className="unit">{c.unit}</span>}
                          </span>
                        ) : (
                          <span className="muted">–</span>
                        )}
                      </td>
                    );
                  })}
                  <td className="ct-buy">
                    {r.recall ? (
                      <a className="btn btn-outline" href={r.href}>See recall</a>
                    ) : !r.buy ? (
                      <a className="btn btn-outline" href={r.href}>See specs</a>
                    ) : (
                      <><a className="btn btn-outline ct-all" href={r.href} aria-label={`All specs for ${r.name}`}>All specs</a><a className="btn" href={r.buy.url} rel="sponsored noopener" target="_blank" data-track="check_price" aria-label={`See ${r.name} at ${r.buy.name}`}>See at {r.buy.name}</a></>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {shown.length === 0 && (
            <p className="ct-empty">{mine && hearted.length === 0 ? <>No {noun} on your list right now. <button type="button" className="ct-clear" onClick={showAll}>Show all {rows.length} {noun}</button></> : unknown.length > 0 ? `Nothing we have numbers for matches. ${unknown.length} more might; we haven't found that spec for them yet.` : 'Nothing matches all of those at once. Try loosening a filter.'}</p>
          )}
        </div>
      </div>
      {mine && !anyActive && differs.size > 0 && <p className="small muted ct-note">Tinted cells are where these differ. Written specs aren't tinted, because two brands rarely word things the same way.</p>}
      {mine && hearted.length === 1 && <p className="small muted ct-note">Heart another one to compare them side by side.</p>}
      {anyActive && <p className="small muted ct-note">{mine ? 'Tinted cells are where these differ.' : 'Tinted cells are the ones you filtered on.'}{unknown.length > 0 && ` Unknown means we haven't found that spec for ${unknown.length === 1 ? `that ${one}` : `those ${noun}`} yet, not that the answer is no.`}</p>}
    </div>
  );
}

function Heart({ id, name, on, next }: { id: string; name: string; on: boolean; next?: Action }) {
  return (
    <button type="button" className="save" aria-pressed={on} aria-label={`Save ${name} to my list`} onClick={() => toggleSaved(id, name, next)}>
      <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><use href="#heart" /></svg>
    </button>
  );
}

function Arrow({ dir }: { dir: 'asc' | 'desc' }) {
  return <span className="ct-arrow" aria-hidden="true">{dir === 'asc' ? '↑' : '↓'}</span>;
}
