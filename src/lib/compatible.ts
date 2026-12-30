// "Strollers compatible with..." pages. Data lives in src/content/compatible/<slug>.json.
import { getCollection, type CollectionEntry } from 'astro:content';
import { getProducts, productSlug, type Product } from './catalog';

export type Compatible = CollectionEntry<'compatible'>;
export const compatibleHref = (c: Compatible) => `/compatible-with/${c.id}`;

/** Every page, or the ones that mention a product (a stroller on the list, or the car seat it's for). */
export async function getCompatible(product?: Product): Promise<Compatible[]> {
  const pages = (await getCollection('compatible')).sort((a, b) => a.data.order - b.data.order);
  if (!product) return pages;
  const slug = productSlug(product);
  return pages.filter(({ data }) => (product.data.category === 'car-seats' ? data.seats.includes(slug) : product.data.category === 'strollers' && data.rows.some((r) => r.product === slug)));
}

const GROUPS = [
  { fit: 'direct', heading: 'Clicks straight on', text: 'Nothing extra to buy.' },
  { fit: 'included', heading: 'Adapter comes with the stroller', text: 'It should be in the box.' },
  { fit: 'adapter', heading: 'Needs an adapter, sold separately', text: 'Buy the one made for this stroller and this car seat brand.' },
] as const;
const isOld = (p: Product) => ['Newer version out', 'Discontinued'].includes(String(p.data.specs.status?.value));

/** The rows joined to their strollers, grouped by how the seat attaches. Strollers under an open recall are left off. */
export async function getMatches({ id, data }: Compatible) {
  const strollers = await getProducts('strollers');
  const find = (slug: string) => {
    const p = strollers.find((x) => productSlug(x) === slug);
    if (!p) throw new Error(`compatible/${id}: "${slug}" isn't a stroller on the site`);
    return p;
  };
  const known = new Set(data.tracked.map((t) => t.id));
  const rows = data.rows.map((r) => {
    if (Array.isArray(r.models)) for (const m of r.models) if (!known.has(m)) throw new Error(`compatible/${id}: "${m}" isn't a tracked model`);
    const product = find(r.product);
    const named = data.tracked.map((t) => ({ ...t, fits: r.models === undefined ? undefined : r.models === 'all' || r.models.includes(t.id) }));
    return { ...r, product, named, old: isOld(product) };
  }).filter((r) => r.product.data.recall.status !== 'open');
  return {
    count: rows.length,
    groups: GROUPS.map((g) => ({ ...g, rows: rows.filter((r) => r.fit === g.fit).sort((a, b) => Number(a.old) - Number(b.old)) })).filter((g) => g.rows.length > 0),
    caution: data.caution.map((c) => ({ ...c, product: find(c.product) })),
  };
}
