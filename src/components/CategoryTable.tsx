import { useMemo, useState } from 'react';
import './CategoryTable.css';

// The sortable, filterable spec table on each category page. Rendered on the
// server first (so every row is in the HTML), then made interactive.

export interface Column { key: string; label: string; unit?: string; text?: boolean }
export interface Row {
  href: string;
  name: string;
  subtype: string;
  recall: boolean;
  cells: Record<string, { text: string; sort?: number | string }>;
  matches: Record<string, boolean>;
  buy: { name: string; url: string };
}
export interface FilterDef { id: string; label: string; spec: string }
interface Props {
  noun: string;
  columns: Column[];
  rows: Row[];
  filters: FilterDef[];
  defaultSort: { key: string; dir: 'asc' | 'desc' };
}

export default function CategoryTable({ noun, columns, rows, filters, defaultSort }: Props) {
  const [active, setActive] = useState<string[]>([]);
  const [sort, setSort] = useState(defaultSort);

  const tinted = new Set(filters.filter((f) => active.includes(f.id)).map((f) => f.spec));
  const shown = useMemo(() => {
    const list = rows.filter((r) => active.every((id) => r.matches[id]));
    return list.sort((a, b) => {
      const av = sort.key === 'name' ? a.name : a.cells[sort.key]?.sort;
      const bv = sort.key === 'name' ? b.name : b.cells[sort.key]?.sort;
      if (av === undefined) return 1;
      if (bv === undefined) return -1;
      const c = typeof av === 'number' && typeof bv === 'number' ? av - bv : String(av).localeCompare(String(bv));
      return sort.dir === 'asc' ? c : -c;
    });
  }, [rows, active, sort]);

  const toggle = (id: string) => setActive((a) => (a.includes(id) ? a.filter((x) => x !== id) : [...a, id]));
  const sortBy = (key: string) => setSort((s) => (s.key === key ? { key, dir: s.dir === 'asc' ? 'desc' : 'asc' } : { key, dir: 'asc' }));

  return (
    <div className="ct">
      {filters.length > 0 && (
        <div className="ct-filters" role="group" aria-label={`Filter ${noun}`}>
          <span className="ct-filter-label">Filter</span>
          {filters.map((f) => (
            <button key={f.id} type="button" className="chip" aria-pressed={active.includes(f.id)} onClick={() => toggle(f.id)}>
              {active.includes(f.id) && <span aria-hidden="true">✓</span>}
              {f.label}
            </button>
          ))}
          {active.length > 0 && (
            <button type="button" className="ct-clear" onClick={() => setActive([])}>Clear filters</button>
          )}
          <span className="ct-count" aria-live="polite">{shown.length} of {rows.length} {noun}</span>
        </div>
      )}
      <p className="small muted ct-scroll-hint">{columns.length} specs per {noun.replace(/s$/, '')}. Scroll the table sideways to see them all; the names stay put.</p>
      <div className="card ct-scroll">
        <table className="ct-table">
          <caption className="visually-hidden">All {noun}, sortable by each column</caption>
          <thead>
            <tr>
              <th scope="col" aria-sort={sort.key === 'name' ? (sort.dir === 'asc' ? 'ascending' : 'descending') : 'none'}>
                <button type="button" onClick={() => sortBy('name')}>Name{sort.key === 'name' && <Arrow dir={sort.dir} />}</button>
              </th>
              {columns.map((c) => (
                <th key={c.key} scope="col" className={c.text ? 'ct-text' : undefined} aria-sort={sort.key === c.key ? (sort.dir === 'asc' ? 'ascending' : 'descending') : 'none'}>
                  <button type="button" onClick={() => sortBy(c.key)}>{c.label}{sort.key === c.key && <Arrow dir={sort.dir} />}</button>
                </th>
              ))}
              <th scope="col"><span className="visually-hidden">Where to buy</span></th>
            </tr>
          </thead>
          <tbody>
            {shown.map((r) => (
              <tr key={r.href}>
                <th scope="row" className="ct-name">
                  <a href={r.href}>{r.name}</a>
                  <span className="ct-sub">{r.subtype}{r.recall && <span className="badge badge-alert">Recall</span>}</span>
                </th>
                {columns.map((c) => (
                  <td key={c.key} data-label={c.label} className={[c.text ? 'ct-text' : '', tinted.has(c.key) ? 'ct-match' : ''].join(' ').trim() || undefined}>
                    {r.cells[c.key] ? (
                      <span>
                        {r.cells[c.key].text}
                        {c.unit && r.cells[c.key].text !== 'Yes' && r.cells[c.key].text !== 'No' && <span className="unit">{c.unit}</span>}
                      </span>
                    ) : (
                      <span className="muted">–</span>
                    )}
                  </td>
                ))}
                <td className="ct-buy">
                  {r.recall ? (
                    <a className="btn btn-outline" href={r.href}>See recall</a>
                  ) : (
                    <a className="btn" href={r.buy.url} rel="sponsored noopener" target="_blank" data-track="check_price" aria-label={`Check price for ${r.name} at ${r.buy.name}`}>Check price</a>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {shown.length === 0 && (
          <p className="ct-empty">Nothing matches all of those at once. Try loosening one filter.</p>
        )}
      </div>
      {active.length > 0 && <p className="small muted ct-note">Tinted cells meet your filters.</p>}
    </div>
  );
}

function Arrow({ dir }: { dir: 'asc' | 'desc' }) {
  return <span className="ct-arrow" aria-hidden="true">{dir === 'asc' ? '↑' : '↓'}</span>;
}
