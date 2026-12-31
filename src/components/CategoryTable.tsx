import { useMemo, useState, useSyncExternalStore, type CSSProperties } from 'react';
import { getSaved, noneSaved, subscribe, toggleSaved } from '../lib/saved';
import './CategoryTable.css';

// The sortable, filterable spec table on each category page. Rendered on the
// server first (so every row is in the HTML), then made interactive.
// Every column has a filter: ranges for numbers, max L/W/H for sizes,
// yes/no for features, and a word search for text specs.

type Kind = 'number' | 'range' | 'dims' | 'bool' | 'text';
type Raw = number | boolean | string | number[];

export interface Column { key: string; label: string; unit?: string; kind: Kind; dims?: string }
export interface Row {
  href: string;
  name: string;
  subtype: string;
  recall: boolean;
  cells: Record<string, { text: string; sort?: number | string; raw: Raw }>;
  matches: Record<string, boolean>;
  buy?: { name: string; url: string };
  /** Set when there's a newer version or it's discontinued. */
  old?: string;
}
/** `specs` are the columns to tint while the filter is on. */
export interface FilterDef { id: string; label: string; specs: string[] }
interface Props {
  noun: string;
  columns: Column[];
  /** Columns kept on the phone cards, in order. The rest only show there while filtered on. */
  cardSpecs: string[];
  /** Already in the order the table opens in. */
  rows: Row[];
  filters: FilterDef[];
}

// One value per filter field. Empty string means "not set".
type FieldState = Record<string, string>;

const num = (s: string) => (s.trim() === '' ? undefined : Number(s));
const words = (s: string) => s.toLowerCase().split(/\s+/).filter(Boolean);

function passes(col: Column, raw: Raw | undefined, f: FieldState): boolean {
  const set = Object.entries(f).filter(([, v]) => v !== '');
  if (set.length === 0) return true;
  if (raw === undefined) return false; // a filter is on and we have no sourced value
  switch (col.kind) {
    case 'number':
    case 'range': {
      const v = Array.isArray(raw) ? raw : [raw as number, raw as number];
      const min = num(f.min ?? ''), max = num(f.max ?? '');
      if (min !== undefined && !Number.isNaN(min) && v[1] < min) return false;
      if (max !== undefined && !Number.isNaN(max) && v[0] > max) return false;
      return true;
    }
    case 'dims': {
      const v = raw as number[];
      return v.every((x, i) => {
        const max = num(f[`d${i}`] ?? '');
        return max === undefined || Number.isNaN(max) || x <= max;
      });
    }
    case 'bool':
      return f.is === '' || String(raw) === f.is;
    case 'text': {
      const hay = String(raw).toLowerCase();
      return words(f.q ?? '').every((w) => hay.includes(w));
    }
  }
}

export default function CategoryTable({ noun, columns, cardSpecs, rows, filters }: Props) {
  const cardOrder = (key: string) => { const i = cardSpecs.indexOf(key); return i < 0 ? cardSpecs.length : i; };
  const saved = useSyncExternalStore(subscribe, getSaved, noneSaved);
  const [active, setActive] = useState<string[]>([]);
  const [fields, setFields] = useState<Record<string, FieldState>>({});
  const [nameQ, setNameQ] = useState('');
  const [types, setTypes] = useState<string[]>([]);
  const [open, setOpen] = useState(false);
  const [sort, setSort] = useState<{ key: string; dir: 'asc' | 'desc' } | null>(null);

  const subtypes = useMemo(() => [...new Set(rows.map((r) => r.subtype))].sort(), [rows]);
  const isSet = (key: string) => Object.values(fields[key] ?? {}).some((v) => v !== '');
  const panelCount = columns.filter((c) => isSet(c.key)).length + (nameQ.trim() ? 1 : 0) + (types.length ? 1 : 0);
  const anyActive = active.length > 0 || panelCount > 0;

  const tinted = new Set([...filters.filter((f) => active.includes(f.id)).flatMap((f) => f.specs), ...columns.filter((c) => isSet(c.key)).map((c) => c.key)]);

  const shown = useMemo(() => {
    const list = rows.filter(
      (r) =>
        active.every((id) => r.matches[id]) &&
        (types.length === 0 || types.includes(r.subtype)) &&
        words(nameQ).every((w) => r.name.toLowerCase().includes(w)) &&
        columns.every((c) => passes(c, r.cells[c.key]?.raw, fields[c.key] ?? {})),
    );
    if (!sort) return list;
    return list.sort((a, b) => {
      const av = sort.key === 'name' ? a.name : a.cells[sort.key]?.sort;
      const bv = sort.key === 'name' ? b.name : b.cells[sort.key]?.sort;
      if (av === undefined) return 1;
      if (bv === undefined) return -1;
      const c = typeof av === 'number' && typeof bv === 'number' ? av - bv : String(av).localeCompare(String(bv));
      return sort.dir === 'asc' ? c : -c;
    });
  }, [rows, columns, active, fields, nameQ, types, sort]);

  // The data's own range, shown as placeholder text so people know what's sensible.
  const extent = useMemo(() => {
    const out: Record<string, number[][]> = {};
    for (const c of columns) {
      if (c.kind !== 'number' && c.kind !== 'range' && c.kind !== 'dims') continue;
      const vals = rows.map((r) => r.cells[c.key]?.raw).filter((v) => v !== undefined) as (number | number[])[];
      const width = c.kind === 'dims' ? (c.dims?.split('×').length ?? 3) : 1;
      out[c.key] = Array.from({ length: width }, (_, i) => {
        const xs = vals.flatMap((v) => (Array.isArray(v) ? (c.kind === 'dims' ? [v[i]] : v) : [v]));
        return xs.length ? [Math.min(...xs), Math.max(...xs)] : [];
      });
    }
    return out;
  }, [rows, columns]);

  const toggle = (id: string) => setActive((a) => (a.includes(id) ? a.filter((x) => x !== id) : [...a, id]));
  const toggleType = (t: string) => setTypes((a) => (a.includes(t) ? a.filter((x) => x !== t) : [...a, t]));
  const setField = (key: string, part: string, value: string) => setFields((f) => ({ ...f, [key]: { ...(f[key] ?? {}), [part]: value } }));
  const clearAll = () => { setActive([]); setFields({}); setNameQ(''); setTypes([]); };
  const sortBy = (key: string) => setSort((s) => (s?.key === key ? { key, dir: s.dir === 'asc' ? 'desc' : 'asc' } : { key, dir: 'asc' }));
  const fmt = (n: number | undefined) => (n === undefined ? '' : String(Math.round(n * 100) / 100));
  const dimNames = (c: Column) => (c.dims ?? 'L × W × H').split('×').map((s) => s.trim());
  const dimWord: Record<string, string> = { L: 'length', W: 'width', H: 'height', D: 'depth' };

  return (
    <div className="ct">
      <div className="ct-filters" role="group" aria-label={`Filter ${noun}`}>
        <span className="ct-filter-label">Quick filters</span>
        {filters.map((f) => (
          <button key={f.id} type="button" className="chip" aria-pressed={active.includes(f.id)} onClick={() => toggle(f.id)}>
            {active.includes(f.id) && <span aria-hidden="true">✓</span>}
            {f.label}
          </button>
        ))}
        <button type="button" className="chip ct-more" aria-expanded={open} aria-controls="ct-panel" onClick={() => setOpen((o) => !o)}>
          {open ? 'Hide filters' : 'All filters'}{panelCount > 0 && <span className="ct-badge">{panelCount}</span>}
        </button>
        {anyActive && <button type="button" className="ct-clear" onClick={clearAll}>Clear all</button>}
        <span className="ct-count" aria-live="polite">{shown.length} of {rows.length} {noun}</span>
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
          {columns.map((c) => {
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
                  <legend className="ct-field-label">{c.label}, at most{c.unit && ` (${c.unit})`}</legend>
                  <div className="ct-pair">
                    {names.map((n, i) => (
                      <label key={n} className="ct-sub">
                        <span>{n}</span>
                        <input className="ct-input" type="number" inputMode="decimal" min="0" step="any" aria-label={`Max ${c.label.toLowerCase()} ${dimWord[n] ?? n}`} placeholder={fmt(extent[c.key]?.[i]?.[1])} value={f[`d${i}`] ?? ''} onChange={(e) => setField(c.key, `d${i}`, e.target.value)} />
                      </label>
                    ))}
                  </div>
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
            <p className="small muted">A {noun.replace(/s$/, '')} with no sourced value for a spec is hidden while that spec's filter is on.</p>
            <button type="button" className="btn btn-outline" onClick={() => { setOpen(false); document.getElementById('ct-results')?.scrollIntoView({ block: 'start' }); }}>
              Show {shown.length} {noun}
            </button>
          </div>
        </div>
      )}

      <p className="small muted ct-scroll-hint">{columns.length} specs per {noun.replace(/s$/, '')}. Scroll the table sideways to see them all; the names stay put.</p>
      <div className="card ct-scroll" id="ct-results">
        <table className="ct-table">
          <caption className="visually-hidden">All {noun}, sortable by each column</caption>
          <thead>
            <tr>
              <th scope="col" aria-sort={sort?.key === 'name' ? (sort.dir === 'asc' ? 'ascending' : 'descending') : 'none'}>
                <button type="button" onClick={() => sortBy('name')}>Name{sort?.key === 'name' && <Arrow dir={sort.dir} />}</button>
              </th>
              {columns.map((c) => (
                <th key={c.key} scope="col" className={c.kind === 'text' ? 'ct-text' : undefined} aria-sort={sort?.key === c.key ? (sort.dir === 'asc' ? 'ascending' : 'descending') : 'none'}>
                  <button type="button" onClick={() => sortBy(c.key)}>{c.label}{sort?.key === c.key && <Arrow dir={sort.dir} />}</button>
                </th>
              ))}
              <th scope="col"><span className="visually-hidden">Where to buy</span></th>
            </tr>
          </thead>
          <tbody>
            {shown.map((r) => (
              <tr key={r.href}>
                <th scope="row" className="ct-name">
                  <div className="ct-name-in">
                    <Heart id={r.href.slice(1)} name={r.name} on={saved.includes(r.href.slice(1))} />
                    <div>
                      <a href={r.href}>{r.name}</a>
                      <span className="ct-sub-type">{r.subtype}{r.old && <span className="badge">{r.old}</span>}{r.recall && <span className="badge badge-alert">Recall</span>}</span>
                    </div>
                  </div>
                </th>
                {columns.map((c) => (
                  <td key={c.key} data-label={c.label} style={{ '--card-order': cardOrder(c.key) } as CSSProperties} className={[cardSpecs.includes(c.key) || tinted.has(c.key) ? '' : 'ct-extra', c.kind === 'text' ? 'ct-text' : '', tinted.has(c.key) && r.cells[c.key] ? 'ct-match' : '', c.key === 'priceUsd' && r.cells[c.key] ? 'ct-price' : ''].filter(Boolean).join(' ') || undefined}>
                    {r.cells[c.key] ? (
                      <span>
                        {r.cells[c.key].text}
                        {c.unit && c.kind !== 'bool' && <span className="unit">{c.unit}</span>}
                      </span>
                    ) : (
                      <span className="muted">–</span>
                    )}
                  </td>
                ))}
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
          <p className="ct-empty">Nothing matches all of those at once. Try loosening a filter.</p>
        )}
      </div>
      {anyActive && <p className="small muted ct-note">Tinted cells meet your filters.</p>}
    </div>
  );
}

function Heart({ id, name, on }: { id: string; name: string; on: boolean }) {
  return (
    <button type="button" className="save" aria-pressed={on} aria-label={`Save ${name} to my list`} onClick={() => toggleSaved(id, name)}>
      <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><use href="#heart" /></svg>
    </button>
  );
}

function Arrow({ dir }: { dir: 'asc' | 'desc' }) {
  return <span className="ct-arrow" aria-hidden="true">{dir === 'asc' ? '↑' : '↓'}</span>;
}
