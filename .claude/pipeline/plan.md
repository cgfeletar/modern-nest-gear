# Build plan: Modern Nest Gear

Status: approved by Caitlyn 2026-12-05 (user gate 1). Last updated 2026-12-05.

## 1. Sitemap

| URL | Page | Main action |
| --- | --- | --- |
| `/` | Home: what this is, the 7 categories, featured "best for" lists | Pick a category or list |
| `/strollers` (and the other 6) | Category hub: intro, filter chips, full sortable spec table, links to its "best for" lists | Filter, then "Check price" or open a product |
| `/strollers/<brand-model>` | Product: key stats, full spec sheet with sources, limits, recall status, "appears in" lists, similar products | "Check price" |
| `/best/<slug>` | "Best for" list: the rule stated up top, matching products in a table with the matching column tinted, short notes on trade-offs | "Check price" |
| `/compare/<a>-vs-<b>` | Head-to-head: two columns, differences highlighted | "Check price" |
| `/strollers/single`, `/strollers/double` | Stroller tables split by seats; single-to-doubles on both (added Dec 6) | Compare |
| `/registry` | Registry checklist: six big items, what each does, smallest sizes with a floor plan, how long each lasts (added Dec 29) | Compare |
| `/how-we-get-our-numbers` | Methodology: sources, conflicts, measurement terms, update schedule | Trust |
| `/disclosure` | Affiliate disclosure | |
| `/privacy` | Privacy (from the starter, updated for analytics and affiliate cookies) | |
| `/corrections` | How to report a wrong number (email link) | |

Categories at launch, in nav order: Strollers, Car seats, Carriers, Bassinets, Cribs, High chairs, Nursery chairs.

## 2. Product counts (target 215)

| Category | Target | Notes |
| --- | --- | --- |
| Strollers | 40 | Full-size, compact/travel, jogging, double |
| Car seats | 40 | Infant, convertible, all-in-one, booster |
| Carriers | 30 | Structured, wrap, hybrid, hip seat |
| High chairs | 30 | Full, convertible, compact/folding |
| Cribs | 25 | Standard, convertible, mini |
| Bassinets | 25 | Standalone, bedside, travel |
| Nursery chairs | 25 | Gliders, recliners, rockers |

Selection: the products parents actually shortlist. Start from registry best-seller lists and major retailers' category pages, then fill each sub-type. Every product must have an official spec page or manual we can cite.

## 3. Data schema

One JSON file per product in `src/content/products/<category>/<slug>.json`, validated by an Astro content collection schema (Zod), so a bad file fails the build.

### Shared fields (every product)

```jsonc
{
  "name": "Vista V3",
  "brand": "UPPAbaby",
  "model": "Vista V3",
  "category": "strollers",
  "subtype": "full-size",
  "modelYear": 2025,
  "gtin": null,
  "lastChecked": "2026-12-08",
  "recall": { "status": "none", "checkedAt": "2026-12-08", "url": null },
  "retailers": [{ "name": "Amazon", "url": "..." }, { "name": "Target", "url": "..." }],
  "manualUrl": "https://...",
  "summary": "One or two plain sentences, in voice, from the specs only.",
  "specs": {
    "weightLb": { "value": 27, "source": "https://manufacturer.com/..." },
    "foldedIn": { "value": [33, 25.5, 12], "source": "https://..." }
  },
  "conflicts": [{ "spec": "weightLb", "otherValue": 26.5, "source": "https://retailer..." }]
}
```

Units are stored in inches and pounds as the manufacturer lists them, with metric shown alongside. Where a source only lists metric, we store the metric value and convert in code, so the original stays traceable.

### Category fields

| Category | Key specs (sortable, filterable) |
| --- | --- |
| Strollers | weight, unfolded L x W x H, folded L x W x H, handlebar min/max height, seat weight limit, max child height, seat recline positions, flat for newborn (yes/no, with or without bassinet), one-hand fold, self-standing fold, basket capacity, wheel type and size, car seat compatibility, converts to double |
| Car seats | type, weight (seat, and carrier for infants), width at widest point, rear-facing weight/height limits, forward-facing limits, booster limits, base included, LATCH and belt install, FAA approved (label), expiration years, harness positions, recline positions |
| Carriers | weight, child weight range, newborn without insert (yes/no), carry positions, waist belt range, strap length range, fabric, breathable mesh panel, hip-healthy acknowledgment (IHDI) |
| Bassinets | weight limit, age limit or developmental limit (rolls over, pushes up), mattress dimensions, footprint L x W, height adjustable, bedside attachable, folds for travel, mattress included, JPMA certified |
| Cribs | converts to (toddler, daybed, full), mattress size standard/mini, mattress height positions, footprint L x W x H, material (solid wood type, MDF), finish certifications (GREENGUARD Gold), assembly time if listed |
| High chairs | weight limit, age range, footprint L x W, folded size, weight, height positions, recline, tray dishwasher safe, harness points, converts to toddler/youth chair, wipe-clean seat |
| Nursery chairs | width x depth x height, seat height, swivel, glide, recline (manual/power), fabric, performance fabric, removable covers, weight capacity, assembly required |

## 4. "Best for" lists (launch set, about 28)

Each rule is measurable from the data. A list builds only if 5+ products match (project rule G). Thresholds get set after the data is in, so each list has a meaningful cut rather than one that matches everything.

| Category | Lists |
| --- | --- |
| Strollers | Tall parents (handlebar max at or above threshold) · Small trunks (smallest folded volume) · Lightweight (under threshold lb) · Newborn-ready without a bassinet · Grows into a double |
| Car seats | 3 across (narrowest width) · Lightest infant carriers · Extended rear-facing (highest rear-facing limits) · FAA approved for flying |
| Carriers | Newborns without an insert · Bigger bodies (widest waist range) · Hot weather (mesh panels) · Back carry |
| Bassinets | Small bedrooms (smallest footprint) · Bedside attach · Folds for travel |
| Cribs | Small spaces (minis) · Converts to a full bed · GREENGUARD Gold certified · Solid wood |
| High chairs | Small apartments (smallest footprint or folds flat) · Grows to a toddler chair · Easiest to clean (dishwasher-safe tray and wipe-clean seat) |
| Nursery chairs | Small nurseries (narrowest) · Reclines · Performance fabric |

## 5. Compare pages

About 30 at launch, only for pairs people actually search ("[product] vs [product]"). Picked from search suggestions and "people also ask" for the top products, not every combination.

## 6. Page sections

**Home:** short intro in voice (what we do, what we don't), category cards (line drawing, count, one standout stat), 6 featured "best for" lists, "How we get our numbers" teaser, Pinterest follow.

**Category hub:** h1 + 2-sentence intro, stat cards (products listed, lightest, most compact fold), filter chips, the sortable table (cards on phones), "best for" lists for this category, a short "what the specs mean" glossary.

**Product:** h1 (brand + model), summary, 3 to 4 stat cards (weight, folded size, limits), "Check price" buttons, full spec sheet grouped by section with source dots, limits and manual link, recall status, sources-disagree notes, "appears in" lists, similar products.

**"Best for" list:** h1, the rule in a callout ("Handlebar extends to 42 in or higher"), why that number matters in one or two lines, the table with the rule column tinted, a short note per product on its trade-off (from the data only), related lists.

## 7. Build phases and Caitlyn's time

| Phase | What happens | Caitlyn's time |
| --- | --- | --- |
| 0. Intake | Brief, DESIGN.md, references, project rules (done, this commit) | 1 hr (done) |
| 1. Plan approval | Review this plan | 0.5 hr |
| 2. Design mockups | Category hub, product page and "best for" page mocked up in Claude Design | 1 hr review |
| 3. Build | Astro site, schema, table component, page templates, SEO, checks, with a 10-product seed per category | none |
| 4. Data | Research and fill the 215 products in batches by category, with a source per spec and a recall check per product | none |
| 5. Spot-check | A random 10% sample (about 22 products) with source links side by side, in a checklist | 3 hrs |
| 6. Review | Screenshots, review report, final copy | 1 hr |
| 7. Launch | Netlify account, DNS, Search Console, Pinterest profile link | 1.5 hrs |
| | **Total** | **about 8 hrs** |

## 8. Upkeep after launch (Claude Duet)

- Monthly: CPSC recall sweep for every brand listed; flag new recalls same day if possible.
- Monthly: check retailer links still work and products aren't discontinued.
- Quarterly: add new models, re-verify specs on the 30 most-viewed products.
- Weekly: 3 to 5 Pinterest pins from "best for" lists and product stats.
- Monthly: short report from Associates and analytics.

## 9. Decisions and open items

- Approved 2026-12-05: the plan, Plausible for analytics, removing Keystatic.
- Contact email: cgfeletar@gmail.com
- Logo: M2, pram on a ruler (files in src/assets/brand/).
- Pinterest: @modernnestgear
