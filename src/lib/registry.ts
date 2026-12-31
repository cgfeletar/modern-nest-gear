// Numbers for the /registry page, worked out from the product data at build time.
// Copy lives in src/data/registry.json.
import data from '../data/registry.json';
import { getProducts, productHref, type Product } from './catalog';

type Dims = number[];
export interface Extreme { value: number; name: string; href: string }

const spec = (p: Product, key: string) => p.data.specs[key]?.value;
const numbers = (list: Product[], key: string, dim?: number) => list.flatMap((p) => {
  const v = spec(p, key);
  const value = dim !== undefined && Array.isArray(v) ? v[dim] : v;
  return typeof value === 'number' ? [{ p, value }] : [];
});
const current = (p: Product) => p.data.recall.status !== 'open' && p.data.retailers.length > 0
  && !['Newer version out', 'Discontinued'].includes(String(spec(p, 'status')));

/** The checklist rows: every product to pick from, plus the item's lowest and highest number and whose they are. */
export async function getChecklist() {
  return Promise.all(data.items.map(async (item) => {
    const all = await getProducts(item.id);
    const products = all.filter((p) => p.data.recall.status !== 'open' && (!item.subtypes || item.subtypes.includes(p.data.subtype)));
    const found = numbers(products, item.spec, item.dim).sort((a, b) => a.value - b.value);
    if (found.length < 2) throw new Error(`registry: not enough "${item.spec}" values in ${item.id}`);
    const extreme = ({ p, value }: (typeof found)[number]): Extreme => ({ value, name: p.data.name, href: productHref(p) });
    const older: Record<string, string> = { 'Newer version out': ' (older version)', Discontinued: ' (discontinued)' };
    const options = products
      .map((p) => ({ href: productHref(p), name: p.data.name + (older[String(spec(p, 'status'))] ?? '') }))
      .sort((a, b) => a.name.localeCompare(b.name, 'en', { numeric: true }));
    return { ...item, options, count: products.length, min: extreme(found[0]), max: extreme(found[found.length - 1]) };
  }));
}

/** Convertible and all-in-one seats, and how many of them start at 5 lb or less. */
export async function getConvertibles() {
  const seats = (await getProducts('car-seats')).filter((p) => ['Convertible', 'All-in-one'].includes(p.data.subtype));
  return { all: seats.length, early: numbers(seats, 'rearFacingLb', 0).filter((x) => x.value <= 5).length };
}

/** The three smallest products per group. Floor space for furniture, folded volume for strollers. */
export async function getSmallest() {
  const size: Record<string, (p: Product) => { dims: Dims; key: string } | undefined> = {
    cribs: (p) => pickDims(p, ['footprintIn']),
    // Overall size counts the canopy or legs, so it's the room it really takes. Some makers list only the base.
    bassinets: (p) => pickDims(p, ['dimsIn', 'footprintIn']),
    'high-chairs': (p) => (['Hook-on', 'Booster'].includes(p.data.subtype) ? undefined : pickDims(p, ['footprintIn'])),
    strollers: (p) => pickDims(p, ['foldedIn']),
  };
  return Promise.all(data.small.groups.map(async (group) => {
    const ranked = (await getProducts(group.id)).filter(current)
      .flatMap((p) => { const s = size[group.id](p); return s ? [{ name: p.data.name, href: productHref(p), dims: group.id === 'strollers' ? [...s.dims].sort((a, b) => b - a) : s.dims.slice(0, 2), floor: s.dims.slice(0, 2), source: p.data.specs[s.key].source }] : []; })
      .sort((a, b) => product(a.dims) - product(b.dims))
      .slice(0, 3);
    if (ranked.length < 3) throw new Error(`registry: fewer than 3 sizes in ${group.id}`);
    return { ...group, ranked };
  }));
}
const product = (d: Dims) => d.reduce((a, b) => a * b, 1);
function pickDims(p: Product, keys: string[]) {
  for (const key of keys) { const v = spec(p, key); if (Array.isArray(v)) return { dims: v, key }; }
  return undefined;
}

const limitSpec: Record<string, [string, number?]> = {
  bassinets: ['weightLimitLb'], 'car-seats': ['rearFacingLb', 1], carriers: ['childWeightLb', 1], strollers: ['seatLimitLb'],
};

/** The timeline rows. Fails the build if a product no longer says what the page says it does. */
export async function getTimeline() {
  return Promise.all(data.timeline.rows.map(async (row) => {
    const item = data.items.find((i) => i.id === row.id)!;
    const products = (await getProducts(row.id)).filter((p) => !item.subtypes || item.subtypes.includes(p.data.subtype));
    const fill: Record<string, number> = {};
    if (limitSpec[row.id]) {
      const vals = numbers(products, ...limitSpec[row.id]).map((x) => x.value);
      const count = (n: number) => vals.filter((v) => v === n).length;
      Object.assign(fill, { min: Math.min(...vals), max: Math.max(...vals), mode: vals.reduce((a, b) => (count(b) > count(a) ? b : a)) });
    }
    if (row.id === 'car-seats') {
      const h = numbers(products, 'rearFacingMaxHeightIn').map((x) => x.value);
      Object.assign(fill, { minHeight: Math.min(...h), maxHeight: Math.max(...h) });
    }
    const refs = row.refs.map((r) => {
      const p = products.find((x) => x.id.endsWith(`/${r.product}`) || x.id === r.product);
      if (!p || !String(spec(p, r.spec)).includes(r.says)) throw new Error(`registry: ${r.product} ${r.spec} no longer says "${r.says}". Update src/data/registry.json.`);
      return { ...r, name: p.data.name, href: productHref(p) };
    });
    return { ...row, name: item.name, text: fillIn(row.text, fill), refs };
  }));
}

export const fillIn = (text: string, values: Record<string, string | number>) => text.replace(/\{(\w+)\}/g, (_, k) => {
  if (values[k] === undefined) throw new Error(`registry: no value for {${k}}`);
  return String(values[k]);
});
