import type { APIRoute } from 'astro';
import { categories } from '../lib/categories';
import { getProducts, getPublishedLists, bestHref } from '../lib/catalog';
import { compareHref, getComparisons } from '../lib/compare';
import { compatibleHref, getCompatible } from '../lib/compatible';
import site from '../data/site.json';

// A plain-text map of the site for AI answer engines. Facts only.
export const GET: APIRoute = async ({ site: url }) => {
  const lines = [`# ${site.name}`, '', `> ${site.description}`, '', 'Specs are compiled from manufacturer pages, manuals and major retailers, each linked to its source. Products are not tested by us.', '', '## Categories'];
  for (const c of categories) {
    const n = (await getProducts(c.slug)).length;
    if (n) lines.push(`- [${c.name}](${new URL(`/${c.slug}`, url)}): ${n} ${c.plural} compared`);
  }
  const lists = await getPublishedLists();
  if (lists.length) {
    lines.push('', '## Shortlists (each built from one measurable rule)');
    for (const { list } of lists) lines.push(`- [${list.data.title}](${new URL(bestHref(list), url)}): ${list.data.ruleText}`);
  }
  const comparisons = await getComparisons();
  if (comparisons.length) {
    lines.push('', '## Head to head');
    for (const { compare: c, a, b } of comparisons) lines.push(`- [${a.data.name} vs. ${b.data.name}](${new URL(compareHref(c), url)}): ${c.data.description}`);
  }
  lines.push('', '## Strollers that fit a car seat');
  for (const c of await getCompatible()) lines.push(`- [${c.data.title}](${new URL(compatibleHref(c), url)}): ${c.data.description}`);
  lines.push('', '## Guides', `- [Baby registry checklist](${new URL('/registry', url)}): six big items, the one number to check on each, the smallest sizes we list and the makers' limits on how long each lasts`);
  lines.push('', '## About', `- [How we get our numbers](${new URL('/how-we-get-our-numbers', url)})`, `- [Affiliate disclosure](${new URL('/disclosure', url)})`, `- [Terms of use](${new URL('/terms', url)})`);
  return new Response(lines.join('\n') + '\n', { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
