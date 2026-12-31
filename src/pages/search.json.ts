import type { APIRoute, ImageMetadata } from 'astro';
import { typeIcons, typeLabel } from '../lib/categories';
import { bestHref, getLiveCategories, getProducts, getPublishedLists, productHref, productSlug, type Product } from '../lib/catalog';
import { compareHref, getComparisons } from '../lib/compare';
import { compatibleHref, getCompatible, getMatches } from '../lib/compatible';
import type { Index, Item } from '../lib/search';

// Everything the site search can find. Built from the same data as the pages, so a new
// product, list or comparison shows up by itself. Ranking is in src/lib/search.ts.

/** Other names people type for each category. */
const ALSO: Record<string, string> = {
  strollers: 'stroller buggy pram pushchair jogger umbrella',
  'car-seats': 'car seat carseat carseats infant seat',
  carriers: 'carrier babywearing',
  bassinets: 'bassinet cosleeper co-sleeper sleeper',
  cribs: 'crib cot',
  'high-chairs': 'high chair highchair highchairs feeding',
  'travel-cribs': 'pack and play pack n play packnplay playard play yard playpen portable crib travel cot',
  'baby-monitors': 'baby monitor video monitor camera audio',
  'bouncers-and-swings': 'baby bouncer swing rocker seat',
  wagons: 'wagon stroller wagon',
};
const files = import.meta.glob<ImageMetadata>('../assets/icons/*.svg', { eager: true, import: 'default' });

export const GET: APIRoute = async () => {
  const icons: string[] = [];
  const icon = (category: string, variant?: string) => {
    const file = [variant && `${category}-${variant}-small`, `${category}-small`].map((n) => n && files[`../assets/icons/${n}.svg`]).find(Boolean);
    if (!file) return undefined;
    if (!icons.includes(file.src)) icons.push(file.src);
    return icons.indexOf(file.src);
  };

  const items: Item[] = [];
  const at = new Map<string, number>();
  const has = (products: Product[]) => products.map((p) => at.get(p.id)!);
  const categories = await getLiveCategories();
  const all = await getProducts();

  for (const p of all) {
    const c = categories.find((x) => x.slug === p.data.category)!;
    const status = String(p.data.specs.status?.value);
    const old = ['Newer version out', 'Discontinued'].includes(status);
    const drawing = typeIcons[c.slug]?.[p.data.subtype];
    const note = p.data.recall.status === 'open' ? ' · Open recall' : old ? ` · ${status}` : '';
    at.set(p.id, items.length);
    items.push({
      kind: 'product', title: p.data.name, href: productHref(p), meta: `${typeLabel(c, p.data.subtype)}${note}`,
      match: `${p.data.name} ${p.data.brand}`, also: `${p.data.subtype} ${ALSO[c.slug] ?? c.singular}`,
      icon: icon(c.slug, drawing && (!drawing.only || drawing.only.test(p.data.name)) ? drawing.icon : undefined),
      ...(old && { old }),
    });
  }
  for (const c of categories) {
    const products = all.filter((p) => p.data.category === c.slug);
    const also = ALSO[c.slug] ?? c.singular;
    items.push({ kind: 'category', title: `All ${c.plural}`, match: c.name, href: `/${c.slug}`, meta: `${products.length} compared`, also: `${also} ${c.subtypes.join(' ')}`, icon: icon(c.slug) });
    for (const v of c.views ?? []) {
      const n = products.filter((p) => v.includes(p.data)).length;
      if (n) items.push({ kind: 'view', title: v.name, href: `/${c.slug}/${v.slug}`, meta: `${n} compared`, also, icon: icon(c.slug, v.slug) });
    }
  }
  for (const { list, products } of await getPublishedLists()) {
    items.push({ kind: 'list', title: list.data.title, href: bestHref(list), meta: `${list.data.ruleText} · ${products.length} match`, also: `${list.data.short} ${list.data.search ?? ''} ${ALSO[list.data.category] ?? ''}`, has: has(products), icon: icon(list.data.category) });
  }
  for (const page of await getCompatible()) {
    const { count, groups } = await getMatches(page);
    const seats = all.filter((p) => p.data.category === 'car-seats' && page.data.seats.includes(productSlug(p)));
    items.push({ kind: 'fit', title: page.data.title, href: compatibleHref(page), meta: `${count} strollers that fit`, also: `${ALSO['car-seats']} adapter travel system ${page.data.tracked.map((t) => t.name).join(' ')}`, has: has([...seats, ...groups.flatMap((g) => g.rows.map((r) => r.product))]), icon: icon('strollers') });
  }
  for (const { compare, a, b } of await getComparisons()) {
    items.push({ kind: 'compare', title: `${a.data.name} vs. ${b.data.name}`, href: compareHref(compare), meta: 'Side by side', also: `${ALSO[compare.data.category] ?? ''} ${compare.data.setups.map((s) => s.label).join(' ')}`, has: has([a, b]), icon: icon(compare.data.category) });
  }
  items.push(
    { kind: 'guide', title: 'Baby registry checklist', href: '/registry', meta: 'Six big items and the one number to check on each', also: 'list newborn essentials small spaces apartment' },
    { kind: 'guide', title: 'How we get our numbers', href: '/how-we-get-our-numbers', meta: 'Where every spec comes from', also: 'sources recalls about tested' },
    { kind: 'guide', title: 'Report a wrong number', href: '/corrections', meta: 'Tell us and we\'ll check it', also: 'correction contact email mistake' },
  );
  return new Response(JSON.stringify({ icons, items } satisfies Index), { headers: { 'Content-Type': 'application/json' } });
};
