// What the saved list and the printed registry need about each product: its name, list price and six key specs.
// Built into /gear.json by src/pages/gear.json.ts.
import type { ImageMetadata } from 'astro';
import { typeIcons } from './categories';
import { cardSpecs, formatValue, fullDate, getLiveCategories, getProducts, productHref, usd } from './catalog';

export interface GearItem {
  name: string;
  cat: string;
  type: string;
  /** Which six specs its card shows: a view's own, like infant car seats, or the category's. */
  set: string;
  price?: string;
  priceOn?: string;
  recall?: boolean;
  /** Set when there's a newer version or it's discontinued. */
  old?: string;
  buy?: { name: string; url: string };
  icon?: string;
  specs: Record<string, string>;
}
export interface GearCategory { name: string; fields: Record<string, { label: string; short: string; unit?: string }>; sets: Record<string, string[]> }
export interface Gear { cats: Record<string, GearCategory>; items: Record<string, GearItem> }

const files = import.meta.glob<ImageMetadata>('../assets/icons/*.svg', { eager: true, import: 'default' });
const iconSrc = (name: string) => files[`../assets/icons/${name}.svg`]?.src;

export async function getGear(): Promise<Gear> {
  const gear: Gear = { cats: {}, items: {} };
  for (const c of await getLiveCategories()) {
    const products = await getProducts(c.slug);
    const fields = c.fields.filter((f) => f.table);
    const sets: Record<string, string[]> = { default: cardSpecs(c.card, fields, products) };
    for (const v of c.views ?? []) if (v.card) sets[v.slug] = cardSpecs(v.card, fields, products.filter((p) => v.includes(p.data)));
    const keys = [...new Set(Object.values(sets).flat())];
    gear.cats[c.slug] = {
      name: c.name, sets,
      fields: Object.fromEntries(keys.map((k) => {
        const f = fields.find((x) => x.key === k)!;
        const short = f.short ?? f.label;
        // Cards have room for the full name of a spec, unless it's a long one. Table columns don't.
        return [k, { label: f.label.length <= 24 ? f.label : short, short, unit: f.type === 'bool' ? undefined : f.unit === 'years' ? 'yr' : f.unit }];
      })),
    };
    for (const p of products) {
      const d = p.data;
      const view = c.views?.find((v) => v.includes(d));
      const drawing = typeIcons[c.slug]?.[d.subtype];
      const variant = drawing && (!drawing.only || drawing.only.test(d.name)) ? iconSrc(`${c.slug}-${drawing.icon}-small`) : undefined;
      const status = String(d.specs.status?.value);
      const price = d.specs.priceUsd;
      gear.items[productHref(p).slice(1)] = {
        name: d.name, cat: c.slug, type: d.subtype,
        set: view?.card ? view.slug : 'default',
        ...(price && { price: usd(price.value as number), priceOn: fullDate(price.asOf!) }),
        ...(d.recall.status === 'open' && { recall: true }),
        ...(['Newer version out', 'Discontinued'].includes(status) && { old: status }),
        ...(d.recall.status !== 'open' && d.retailers[0] && { buy: { name: d.retailers[0].name, url: d.retailers[0].url } }),
        icon: variant ?? iconSrc(`${c.slug}-small`),
        specs: Object.fromEntries(keys.filter((k) => d.specs[k]).map((k) => [k, formatValue(fields.find((f) => f.key === k)!, d.specs[k].value)])),
      };
    }
  }
  return gear;
}
