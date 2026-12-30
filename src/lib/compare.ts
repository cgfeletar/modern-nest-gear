// Head-to-head pages (/compare/<slug>). Copy lives in src/content/compare/<slug>.json;
// every number in it is a token filled from the product data here.
//   {a.weightLb} {b.weightLb}   the spec, with its unit
//   {gap.basketLimitLb}         the difference between the two
//   {gap.setup.two}             the price difference for a setup
import { getCollection, type CollectionEntry } from 'astro:content';
import { categoryBySlug, PRICE_GROUP, type SpecField } from './categories';
import { fieldOf, formatWithUnit, getProducts, productSlug, usd, type Product } from './catalog';

export type Compare = CollectionEntry<'compare'>;
export type Key = 'a' | 'b';
export const compareHref = (c: Compare) => `/compare/${c.id}`;
// Brands list the sides of a folded product in different orders, so line them up longest first.
const LONGEST_FIRST = new Set(['foldedIn']);
/** A spec as text, with folded sizes in the same order on both sides. */
export const showSpec = (f: SpecField, v: Parameters<typeof formatWithUnit>[1]) => formatWithUnit(f, LONGEST_FIRST.has(f.key) && Array.isArray(v) ? [...v].sort((x, y) => y - x) : v);
const cents = (n: number) => Math.round(n * 100) / 100;

export interface Comparison { compare: Compare; a: Product; b: Product }

/** Every head-to-head, or the ones for a category or product. One with an open recall isn't built. */
export async function getComparisons(filter: { category?: string; product?: Product } = {}): Promise<Comparison[]> {
  const out: Comparison[] = [];
  for (const compare of await getCollection('compare')) {
    const { category } = compare.data;
    if (filter.category && filter.category !== category) continue;
    const products = await getProducts(category);
    const find = (slug: string) => {
      const p = products.find((x) => productSlug(x) === slug);
      if (!p) throw new Error(`compare/${compare.id}: "${slug}" isn't a product in ${category}`);
      return p;
    };
    const a = find(compare.data.a.product);
    const b = find(compare.data.b.product);
    if ([a, b].some((p) => p.data.recall.status === 'open')) continue;
    if (filter.product && ![a.id, b.id].includes(filter.product.id)) continue;
    out.push({ compare, a, b });
  }
  return out;
}

const val = (p: Product, key: string) => p.data.specs[key]?.value;

/** The parts and total for each setup, like "two seats". */
export function getSetups({ compare, a, b }: Comparison) {
  const price = (p: Product, names: string[]) => {
    const base = p.data.specs.priceUsd;
    if (typeof base?.value !== 'number') throw new Error(`compare/${compare.id}: ${p.data.name} has no price`);
    const parts = names.map((n) => {
      const add = p.data.addOns.find((x) => x.name === n);
      if (!add) throw new Error(`compare/${compare.id}: ${p.data.name} has no add-on "${n}"`);
      return add;
    });
    return { total: cents(parts.reduce((t, x) => t + x.price, base.value)), parts, dates: [base.asOf!, ...parts.map((x) => x.asOf)] };
  };
  return compare.data.setups.map((s) => ({ ...s, a: price(a, s.a), b: price(b, s.b) }));
}

export function fill(text: string, c: Comparison) {
  const { a, b, compare } = c;
  return text.replace(/\{([^}]+)\}/g, (_, token: string) => {
    const fail = (): never => { throw new Error(`compare/${compare.id}: can't fill {${token}}`); };
    const [who, key, id] = token.split('.');
    if (who === 'gap' && key === 'setup') {
      const s = getSetups(c).find((x) => x.id === id);
      return s ? usd(cents(Math.abs(s.a.total - s.b.total))) : fail();
    }
    const field = fieldOf(compare.data.category, key) ?? fail();
    if (who === 'gap') {
      const [x, y] = [val(a, key), val(b, key)];
      return typeof x === 'number' && typeof y === 'number' ? formatWithUnit(field, cents(Math.abs(x - y))) : fail();
    }
    const v = who === 'a' ? val(a, key) : who === 'b' ? val(b, key) : fail();
    return v === undefined ? fail() : showSpec(field, v);
  });
}

/** The "look at this one if" lines, with any claim about more or less checked against the data. */
export function getFit(c: Comparison, key: Key) {
  const [mine, other] = key === 'a' ? [c.a, c.b] : [c.b, c.a];
  return c.compare.data.fit[key].map((line) => {
    if (line.check) {
      const [x, y] = [val(mine, line.check.spec), val(other, line.check.spec)];
      const ok = typeof x === 'number' && typeof y === 'number' && (line.check.is === 'more' ? x > y : x < y);
      if (!ok) throw new Error(`compare/${c.compare.id}: "${line.text}" is no longer true for ${mine.data.name}`);
    }
    return { text: fill(line.text, c), source: line.source };
  });
}

// About a product's own history, or folded into another row.
const SKIP = new Set(['replaces', 'whatChanged', 'weightIncludes']);

/** Rows for the full table, grouped like the product pages. A row needs a value on at least one side. */
export function getRows({ compare, a, b }: Comparison) {
  const cat = categoryBySlug[compare.data.category];
  const text = (f: SpecField, p: Product) => {
    const v = val(p, f.key);
    if (v === undefined) return undefined;
    return showSpec(f, v);
  };
  const rows = cat.fields.filter((f) => !SKIP.has(f.key) && (a.data.specs[f.key] || b.data.specs[f.key])).map((f) => {
    const [ta, tb] = [text(f, a), text(f, b)];
    const measured = f.type !== 'text' || compare.data.differs.includes(f.key);
    return {
      field: f,
      dims: LONGEST_FIRST.has(f.key) ? 'longest side first' : f.dims,
      cells: [{ text: ta, spec: a.data.specs[f.key], product: a }, { text: tb, spec: b.data.specs[f.key], product: b }],
      differs: measured && ta !== undefined && tb !== undefined && ta !== tb,
    };
  });
  const names = [...new Set(rows.map((r) => r.field.group))].sort((x, y) => Number(y === PRICE_GROUP) - Number(x === PRICE_GROUP));
  return names.map((name) => ({ name, rows: rows.filter((r) => r.field.group === name) }));
}
