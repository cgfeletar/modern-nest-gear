import startOrders from '../data/start-order.json';
import { getCollection, type CollectionEntry } from 'astro:content';
import { categories, categoryBySlug, type Filter, type Rule, type SpecField, type View } from './categories';

export type Product = CollectionEntry<'products'>;
export type BestList = CollectionEntry<'best'>;
type Value = number | boolean | string | number[];

/** A "best for" list only builds when at least this many products match (project rule G). */
export const MIN_LIST_SIZE = 5;

export const productSlug = (p: Product) => p.id.split('/').pop()!;
export const productHref = (p: Product) => `/${p.data.category}/${productSlug(p)}`;
export const bestHref = (b: BestList) => `/best/${b.id}`;

/** A category stays off the site until it has this many products (Caitlyn, Dec 31, 2026). */
export const MIN_CATEGORY_SIZE = 15;

/** Products in categories big enough to show. Everything that lists products goes through here, so a small
 *  category has no page, search result or link. Layout fixtures (MNG_FIXTURES=1) show every category. */
async function liveProducts() {
  const all = await getCollection('products');
  if (process.env.MNG_FIXTURES === '1') return all;
  const count = (slug: string) => all.filter((p) => p.data.category === slug).length;
  const big = new Set(categories.filter((c) => count(c.slug) >= MIN_CATEGORY_SIZE).map((c) => c.slug));
  return all.filter((p) => big.has(p.data.category));
}

export async function getProducts(category?: string) {
  const all = await liveProducts();
  return all
    .filter((p) => !category || p.data.category === category)
    .sort((a, b) => a.data.name.localeCompare(b.data.name));
}

/** The products on a view's page, with that view's spec swaps applied (two-seat weight on the double page). */
export function inView(products: Product[], view: View): Product[] {
  return products.filter((p) => view.includes(p.data)).map((p) => {
    const specs = { ...p.data.specs };
    for (const s of view.swap ?? []) {
      if (s.except?.includes(p.data.subtype)) continue;
      if (specs[s.from]) specs[s.spec] = specs[s.from];
      else delete specs[s.spec];
    }
    return { ...p, data: { ...p.data, specs } };
  });
}

// Show the number as the source gives it (up to 2 decimals): 16.73 stays 16.73, never rounded to 16.7.
const num = (n: number) => String(Math.round(n * 100) / 100);
const metricOf: Record<string, (n: number) => string> = {
  in: (n) => `${Math.round(n * 2.54)} cm`,
  lb: (n) => `${(n * 0.4536).toFixed(1)} kg`,
  ft: (n) => `${Math.round(n * 0.3048)} m`,
};

/** $1,099 for whole dollars, $999.95 otherwise. */
export const usd = (n: number) => `$${n.toLocaleString('en-US', { minimumFractionDigits: Number.isInteger(n) ? 0 : 2, maximumFractionDigits: 2 })}`;

/** A size's sides in the order we show them: longest first when it can go in any way round, otherwise as the maker lists them. */
export const sides = (field: SpecField, v: number[]) => (field.anyWay ? [...v].sort((a, b) => b - a) : v);
/** What the numbers in a size are, for the small label next to it. */
export const dimsLabel = (field: SpecField) => (field.anyWay ? 'longest side first' : field.dims);

/** The value as text, without its unit. */
export function formatValue(field: SpecField, v: Value | undefined): string {
  if (v === undefined) return '–';
  if (field.type === 'bool') return v ? 'Yes' : 'No';
  if (field.type === 'range' && Array.isArray(v)) return `${num(v[0])} to ${num(v[1])}`;
  if (field.type === 'dims' && Array.isArray(v)) return sides(field, v).map(num).join(' × ');
  if (typeof v === 'number') return field.unit === 'usd' ? usd(v) : num(v);
  return String(v);
}

/** The value with its unit, for prose and the spec sheet. */
export function formatWithUnit(field: SpecField, v: Value | undefined): string {
  const text = formatValue(field, v);
  if (v === undefined || !field.unit || field.unit === 'usd') return text;
  if (field.unit === 'years') return `${text} years`;
  return `${text} ${field.unit}`;
}

/** Metric equivalent for single numbers in inches or pounds, shown small. */
export function metric(field: SpecField, v: Value | undefined): string | undefined {
  if (typeof v !== 'number' || !field.unit || !metricOf[field.unit]) return undefined;
  return metricOf[field.unit](v);
}

/** A number to sort and filter on: volume for dims, the top of a range, 1/0 for yes/no. */
export function sortValue(field: SpecField | undefined, v: Value | undefined): number | string | undefined {
  if (v === undefined || !field) return undefined;
  if (Array.isArray(v)) return field.type === 'range' ? v[1] : v.reduce((a, b) => a * b, 1);
  if (typeof v === 'boolean') return v ? 1 : 0;
  return v;
}

/** The six specs on a product's card: the category's or view's own picks, then the short columns the most products fill. The price is shown apart. */
export function cardSpecs(picks: string[], fields: SpecField[], products: Product[]): string[] {
  const known = (key: string) => products.filter((p) => p.data.specs[key]).length;
  const spare = fields.filter((f) => f.type !== 'text').map((f) => f.key).sort((a, b) => known(b) - known(a));
  return [...new Set([...picks, ...spare])].filter((k) => k !== 'priceUsd' && known(k) > 0 && fields.some((f) => f.key === k)).slice(0, 6);
}

/** Worth an empty row? No when the spec doesn't apply to this kind of product. */
export function applies(field: SpecField, p: Product): boolean {
  if (field.only && !field.only.includes(p.data.subtype)) return false;
  if (field.unless && p.data.specs[field.unless]?.value === false) return false;
  return true;
}

export function fieldOf(category: string, key: string) {
  return categoryBySlug[category].fields.find((f) => f.key === key);
}

/** One dimension of a size (0 = L, 1 = W, 2 = H) when `dim` is set, otherwise the usual sort value. */
function pick(field: SpecField | undefined, v: Value | undefined, dim?: number) {
  if (dim !== undefined && Array.isArray(v)) return v[dim];
  return sortValue(field, v);
}

/** Does the product pass a quick-filter chip? */
export function passesFilter(p: Product, f: Filter): boolean {
  if (f.subtype) return p.data.subtype === f.subtype;
  if (f.any) return f.any.some((r) => meets(p, r));
  return meets(p, f as Rule);
}

/** Can't tell whether it passes: it didn't, but only because a spec that applies to it is blank. */
export function unknownFor(p: Product, f: Filter): boolean {
  if (f.subtype || passesFilter(p, f)) return false;
  return (f.any ?? [f as Rule]).some((r) => !p.data.specs[r.spec] && applies(fieldOf(p.data.category, r.spec)!, p));
}

export function meets(p: Product, rule: Rule): boolean {
  const field = fieldOf(p.data.category, rule.spec);
  const v = pick(field, p.data.specs[rule.spec]?.value, rule.dim);
  if (v === undefined) return false;
  const target = typeof rule.value === 'boolean' ? (rule.value ? 1 : 0) : rule.value;
  if (rule.op === 'eq') return v === target;
  if (rule.op === 'match') return new RegExp(String(rule.value), 'i').test(String(v));
  if (typeof v !== 'number' || typeof target !== 'number') return false;
  return rule.op === 'gte' ? v >= target : v <= target;
}

export function sortProducts(list: Product[], category: string, spec: string, dir: 'asc' | 'desc', dim?: number) {
  const field = fieldOf(category, spec);
  return [...list].sort((a, b) => {
    const av = pick(field, a.data.specs[spec]?.value, dim);
    const bv = pick(field, b.data.specs[spec]?.value, dim);
    if (av === undefined) return 1;
    if (bv === undefined) return -1;
    const c = typeof av === 'number' && typeof bv === 'number' ? av - bv : String(av).localeCompare(String(bv));
    return dir === 'asc' ? c : -c;
  });
}

/** The product with its next version, or else the one before it. Fails the build on a slug that doesn't exist. */
export async function getVersionPair(p: Product): Promise<{ newer: Product; older: Product } | undefined> {
  const all = await getProducts(p.data.category);
  const newer = all.find((x) => x.data.previousVersion === productSlug(p));
  if (newer) return { newer, older: p };
  if (!p.data.previousVersion) return undefined;
  const older = all.find((x) => productSlug(x) === p.data.previousVersion);
  if (!older) throw new Error(`${p.id}: previousVersion "${p.data.previousVersion}" isn't a product in ${p.data.category}`);
  return { newer: p, older };
}

/**
 * The order a category table opens in: the names in start-order.json first, then the rest by the
 * category's default spec, with replaced and discontinued models last. A starting point, not a ranking.
 */
export function startOrder(products: Product[], cat: { slug: string; defaultSort: { spec: string; dir: 'asc' | 'desc' } }, all: Product[]): Product[] {
  const first = (startOrders as Record<string, string[]>)[cat.slug] ?? [];
  const unknown = first.filter((slug) => !all.some((p) => productSlug(p) === slug));
  if (unknown.length) throw new Error(`start-order.json: no ${cat.slug} product called ${unknown.join(', ')}`);
  const isOld = (p: Product) => ['Newer version out', 'Discontinued'].includes(String(p.data.specs.status?.value));
  const place = (p: Product) => {
    if (isOld(p)) return first.length + 1;
    const i = first.indexOf(productSlug(p));
    return i < 0 || p.data.recall.status === 'open' ? first.length : i;
  };
  // sort() is stable, so products in the same place keep the spec order.
  return sortProducts(products, cat.slug, cat.defaultSort.spec, cat.defaultSort.dir).sort((a, b) => place(a) - place(b));
}

/** Products on a "best for" list: every rule met, no open recall, still sold somewhere, sorted. */
export async function listProducts(list: BestList) {
  const pool = (await getProducts(list.data.category)).filter((p) => p.data.recall.status !== 'open' && p.data.retailers.length > 0);
  const matching = pool.filter((p) => list.data.rules.every((r) => meets(p, r)));
  return sortProducts(matching, list.data.category, list.data.sort.spec, list.data.sort.dir, list.data.sort.dim);
}

/** The "best for" lists that have enough products to publish. */
export async function getPublishedLists(category?: string) {
  const lists = await getCollection('best');
  const out: { list: BestList; products: Product[] }[] = [];
  for (const list of lists) {
    if (category && list.data.category !== category) continue;
    const products = await listProducts(list);
    if (products.length >= MIN_LIST_SIZE) out.push({ list, products });
  }
  return out;
}

export const monthYear = (d: Date) => d.toLocaleDateString('en-US', { month: 'short', year: 'numeric', timeZone: 'UTC' });
export const fullDate = (d: Date) => d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' });

/** Categories with enough products to show, so navigation never links to a missing page. */
export async function getLiveCategories() {
  const all = await liveProducts();
  return categories.filter((c) => all.some((p) => p.data.category === c.slug));
}
