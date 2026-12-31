import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { categoryBySlug, categorySlugs } from './lib/categories';

// A spec value always travels with the page it came from (project rule A).
const spec = z.object({
  value: z.union([z.number(), z.boolean(), z.string().min(1), z.array(z.number()).min(2).max(3)]),
  source: z.url(),
  note: z.string().optional(),
  /** The day we saw it. Required for prices, because they move. */
  asOf: z.coerce.date().optional(),
});

// Something you can buy with the product, for the add-it-up calculator.
const addOn = z.object({
  name: z.string(),
  price: z.number().positive(),
  source: z.url(),
  asOf: z.coerce.date(),
  /** When you need it ("To seat a second child"). Leave out for a nice-to-have. */
  neededFor: z.string().optional(),
});

// Layout fixtures (made-up "Example" products) only load with MNG_FIXTURES=1,
// for checking templates before real data exists. They never ship.
const withFixtures = process.env.MNG_FIXTURES === '1';

const products = defineCollection({
  loader: glob({ pattern: withFixtures ? ['products/**/*.json', 'fixtures/products/**/*.json'] : 'products/**/*.json', base: './src/content' }),
  schema: z
    .object({
      name: z.string(),
      brand: z.string(),
      model: z.string(),
      category: z.enum(categorySlugs),
      subtype: z.string(),
      gtin: z.string().optional(),
      summary: z.string().min(20),
      lastChecked: z.coerce.date(),
      recall: z.object({
        status: z.enum(['none', 'open', 'resolved']),
        checkedAt: z.coerce.date(),
        url: z.url().optional(),
        note: z.string().optional(),
        // An open NHTSA or CPSC investigation with no recall: shown as a note, product stays listed.
        investigation: z
          .object({ id: z.string(), opened: z.coerce.date(), about: z.string().min(10), url: z.url() })
          .optional(),
        // A recall in another country with no US one: shown as a note, product stays listed.
        abroad: z.object({ country: z.string(), about: z.string().min(10), url: z.url() }).optional(),
      }),
      manualUrl: z.url().optional(),
      /** The brand's own page. Left out when the brand took it down and nothing replaced it. */
      productUrl: z.url().optional(),
      /** Empty only for a product with a newer version out, or a discontinued one, that no store we checked still sells. */
      retailers: z.array(z.object({ name: z.string(), url: z.url() })),
      /** Slug of the version this one replaced, in the same category. Turns on the side-by-side. */
      previousVersion: z.string().optional(),
      specs: z.record(z.string(), spec),
      addOns: z.array(addOn).default([]),
      conflicts: z
        .array(z.object({ spec: z.string(), otherValue: z.union([z.number(), z.boolean(), z.string(), z.array(z.number())]), source: z.url() }))
        .default([]),
    })
    .superRefine((p, ctx) => {
      const cat = categoryBySlug[p.category];
      if (!cat.subtypes.includes(p.subtype)) {
        ctx.addIssue({ code: 'custom', path: ['subtype'], message: `"${p.subtype}" is not a ${cat.singular} subtype (${cat.subtypes.join(', ')})` });
      }
      // productUrl is the brand's own page; retailer links go in retailers.
      const retailerHosts = /(^|\.)(target|amazon|babylist|albeebaby|potterybarnkids|bloomingdales|walmart|zola|rei|kohls|nordstrom|costco|buybuybaby|macrobaby|snugglebugz|dillards|abt|well)\.(com|ca)$/;
      if (p.productUrl && retailerHosts.test(new URL(p.productUrl).hostname)) {
        ctx.addIssue({ code: 'custom', path: ['productUrl'], message: `productUrl should be ${p.brand}'s own page, not a retailer (${new URL(p.productUrl).hostname})` });
      }
      if (p.recall.status !== 'none' && (!p.recall.url || !p.recall.note)) {
        ctx.addIssue({ code: 'custom', path: ['recall'], message: 'a recall needs the CPSC or NHTSA link and a note on which units it covers' });
      }
      const fields = Object.fromEntries(cat.fields.map((f) => [f.key, f]));
      const status = p.specs.status?.value;
      if (status !== undefined && !['Current', 'Newer version out', 'Discontinued'].includes(String(status))) ctx.addIssue({ code: 'custom', path: ['specs', 'status'], message: 'status is Current, Newer version out or Discontinued' });
      if (p.retailers.length === 0 && !['Newer version out', 'Discontinued'].includes(String(status))) ctx.addIssue({ code: 'custom', path: ['retailers'], message: 'needs a store link unless its status is Newer version out or Discontinued' });
      if (p.specs.priceUsd && !p.specs.priceUsd.asOf) ctx.addIssue({ code: 'custom', path: ['specs', 'priceUsd'], message: 'a price needs the date we saw it (asOf)' });
      if (p.addOns.length && !p.specs.priceUsd) ctx.addIssue({ code: 'custom', path: ['addOns'], message: 'add-ons need the product\'s own priceUsd to add up to' });
      for (const [key, s] of Object.entries(p.specs)) {
        const field = fields[key];
        if (!field) {
          ctx.addIssue({ code: 'custom', path: ['specs', key], message: `unknown ${cat.singular} spec "${key}"` });
          continue;
        }
        const v = s.value;
        const ok =
          (field.type === 'number' && typeof v === 'number') ||
          (field.type === 'bool' && typeof v === 'boolean') ||
          (field.type === 'text' && typeof v === 'string') ||
          (field.type === 'range' && Array.isArray(v) && v.length === 2 && v[0] <= v[1]) ||
          (field.type === 'dims' && Array.isArray(v) && v.length === (field.dims?.split('×').length ?? 3));
        if (!ok) ctx.addIssue({ code: 'custom', path: ['specs', key, 'value'], message: `"${key}" should be a ${field.type}${field.dims ? ` (${field.dims})` : ''}` });
      }
      // The brand is the source of truth: a brand-sourced value never gets a "sources disagree" note,
      // and a store value that the brand contradicts should be swapped for the brand's.
      const site = (u: string) => new URL(u).hostname.split('.').slice(-2).join('.');
      const brandSite = p.productUrl && site(p.productUrl);
      for (const c of p.conflicts) {
        const s = p.specs[c.spec];
        if (!s) { ctx.addIssue({ code: 'custom', path: ['conflicts'], message: `conflict for "${c.spec}", which has no value` }); continue; }
        if (site(s.source) === brandSite) ctx.addIssue({ code: 'custom', path: ['conflicts'], message: `"${c.spec}" comes from ${p.brand}, so it can't have a conflict: the brand wins` });
        else if (site(c.source) === brandSite) ctx.addIssue({ code: 'custom', path: ['conflicts'], message: `${p.brand} lists "${c.spec}" as ${JSON.stringify(c.otherValue)}: use the brand's value instead of a conflict` });
      }
    }),
});

// A "best for" list is a saved filter with a measurable rule (project rule G).
const best = defineCollection({
  loader: glob({ pattern: '**/*.json', base: './src/content/best' }),
  schema: z.object({
    category: z.enum(categorySlugs),
    title: z.string(),
    /** The browser tab and Google title, in words people search. 41 characters at most. Uses `title` when left out. */
    searchTitle: z.string().max(41).optional(),
    short: z.string(),
    /** Other words people type to find this list. Only used by the site search. */
    search: z.string().optional(),
    intro: z.string(),
    // dim picks one side of a size (0 = L, 1 = W, 2 = H); without it a size compares by volume.
    rules: z.array(z.object({ spec: z.string(), op: z.enum(['gte', 'lte', 'eq']), value: z.union([z.number(), z.boolean(), z.string()]), dim: z.number().int().min(0).max(2).optional() })).min(1),
    ruleText: z.string(),
    why: z.object({ text: z.string(), source: z.url() }).optional(),
    sort: z.object({ spec: z.string(), dir: z.enum(['asc', 'desc']), dim: z.number().int().min(0).max(2).optional() }),
    highlight: z.array(z.string()).min(1),
    related: z.array(z.string()).default([]),
  }),
});

// A head-to-head of two products (/compare/<slug>). Numbers in the copy are tokens filled from the specs.
const side = z.object({ product: z.string(), short: z.string() });
const fitLine = z.object({
  text: z.string(),
  source: z.url().optional(),
  /** The build fails if this stops being true, so the line can't outlive the numbers. */
  check: z.object({ spec: z.string(), is: z.enum(['more', 'less']) }).optional(),
});
const compare = defineCollection({
  loader: glob({ pattern: '**/*.json', base: './src/content/compare' }),
  schema: z.object({
    category: z.enum(categorySlugs),
    a: side,
    b: side,
    title: z.string(),
    description: z.string(),
    intro: z.string(),
    /** What a setup costs: the list price plus the named add-ons on each product. */
    setups: z.array(z.object({ id: z.string(), label: z.string(), note: z.string().optional(), a: z.array(z.string()), b: z.array(z.string()) })).default([]),
    setupNote: z.string().optional(),
    headline: z.array(z.object({ label: z.string(), spec: z.string().optional(), setup: z.string().optional(), text: z.string() })).min(2).max(4),
    same: z.string(),
    fit: z.object({ a: z.array(fitLine).min(1), b: z.array(fitLine).min(1) }),
    /** Written specs to tint as different. Measurements and yes/no answers are compared automatically. */
    differs: z.array(z.string()).default([]),
  }),
});

// Strollers that fit a car seat family (/compatible-with/<slug>). Every match carries the page that says so.
const compatible = defineCollection({
  loader: glob({ pattern: '**/*.json', base: './src/content/compatible' }),
  schema: z.object({
    order: z.number(),
    title: z.string(),
    /** "Nuna PIPA": used mid-sentence. */
    seat: z.string(),
    short: z.string(),
    description: z.string(),
    intro: z.string(),
    checked: z.coerce.date(),
    /** Car seats on this site the page is for, so their pages can link here. */
    seats: z.array(z.string()),
    /** Models shown as columns. */
    tracked: z.array(z.object({ id: z.string(), name: z.string() })),
    rows: z.array(z.object({
      product: z.string(),
      fit: z.enum(['direct', 'included', 'adapter']),
      /** Who says it fits. */
      by: z.string(),
      source: z.url(),
      /** 'all', or the tracked models the source names. Left out when the source names no models. */
      models: z.union([z.literal('all'), z.array(z.string())]).optional(),
      note: z.string().optional(),
    })).min(5),
    caution: z.array(z.object({ product: z.string(), text: z.string(), label: z.string(), source: z.url() })),
  }),
});

export const collections = { products, best, compare, compatible };
