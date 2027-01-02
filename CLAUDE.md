# Modern Nest Gear

A baby gear spec-comparison site (modernnestgear.com) built from Caitlyn's site-starter. It earns from affiliate links. The goal: parents compare real numbers, with a source for every one, in a design that feels soft and calm rather than like a spreadsheet.

The site-starter was written for local businesses. **Read "Project rules" below first: they replace the house rules that only make sense for a local business.**

## Read first, every session

1. `.agents/product-marketing.md` (also `PRODUCT.md`): the client brief. Business facts, audience, voice, main action.
2. `DESIGN.md`: the design system for this client.
3. `references/`: screenshots and URLs of sites the client and Caitlyn chose. Open each file and each URL, then study what they share before designing.
4. `docs/lessons.md`: what went wrong on past builds.
5. `.claude/pipeline/plan.md`: the build plan, data schema and "best for" rules.

If the brief or DESIGN.md is still the empty template, stop and fill them first (`/build-site` stage 0 does this).

## How to build

Run `/build-site`. It walks the pipeline in `.claude/skills/build-site/SKILL.md` with two approval gates. For small changes after launch, edit directly and run `npm run verify`.


## Project rules (win over the house rules below where they conflict)

The house rules were written for local businesses. For this site:

A. **Every spec has a source.** Each product's specs live in `src/content/products/<category>/<slug>.json`. Every spec value carries a source URL (manufacturer spec page or manual first, then a major retailer listing). A spec with no source isn't shipped; `check-site` fails the build. The brand is the source of truth: if the brand states a value, use it, even when retailers say otherwise, and don't record a conflict (the build fails if a brand-sourced spec has one). Only when the brand says nothing and other sources disagree, keep the best-labeled value, record the other in `conflicts`, and the page shows a "sources disagree" note. This covers every product and every field (confirmed by Caitlyn, Dec 28, 2026): look for the maker's own number before settling for a store's, and don't log a store's disagreement as an open question once the maker has answered. If two of the maker's own US documents disagree, use the product page and note it, except on a limit (child weight or height, basket load): there, show the lower number and note the other. Anything that needs Caitlyn's own check goes in `docs/check-these.md`. This is house rule 6 made strict: never estimate, convert loosely, or fill a gap from memory. A missing value shows as an en dash.

B. **Every product has a `lastChecked` date and a recall check.** Before a product ships, check recalls for that brand and model: CPSC (cpsc.gov/Recalls) for strollers and nursery gear, NHTSA (nhtsa.gov/recalls) for car seats. A product under an open recall is shown with a recall badge and link, and is excluded from every "best for" list.

C. **We don't test products and never say we do.** No star ratings, no "our pick", no "tested", no fake reviews or testimonials, no aggregateRating in schema. A "best for" page means "these products meet this measurable rule", and the page states the rule.

D. **No safety advice beyond the label.** Repeat the manufacturer's limits (weight, height, age, use) exactly. Link to the manual. Never write that something is "safe" or "safer". Safe-sleep and car seat installation questions point to AAP and NHTSA resources.

E. **Affiliate disclosure on every page with a retailer link**, above the first link, plus a full disclosure page. Amazon's required line ("As an Amazon Associate I earn from qualifying purchases") goes in the footer and on the disclosure page once the account is approved. Retailer links use `rel="sponsored noopener"`.

F. **No scraped product photos.** Use Caitlyn's category icons and paintings (DESIGN.md §6) until images come through an approved retailer image API.

G. **"Best for" pages are generated from data, with guardrails.** Each is a saved filter defined in `src/content/best/<slug>.json` with a measurable rule. A page only builds if at least 5 non-recalled products match. Never create a page per possible filter combination.

H. **What doesn't apply here:** house rules 1 (business facts and Google Business Profile), 5 (phone on first screen, contact form), 7 as written (no client editor; content still lives in data files), the local SEO step in the seo agent, and `LocalBusinessSchema`. Use `Organization` + `WebSite` sitewide, `BreadcrumbList` everywhere, `ItemList` on category and "best for" pages, and `Product` (name, brand, model, gtin when sourced, no ratings or prices we can't keep current) on product pages.

I. **Copy voice** follows the brief: warm, a bit funny, straight to the point, like a friend who knows everything about baby gear. No cutesy baby talk. Humor never touches safety info, spec labels or disclosures.

J. **Prices are dated list prices.** (Changed by Caitlyn, Dec 2026.) `priceUsd` is the brand's own regular US price, with its source and the day we saw it (`asOf`); a major retailer's regular price only when the brand doesn't publish one. Never store a sale price, and never copy a price from Amazon: Amazon only allows prices served by its own links or API. The page always shows the date, buttons name the store ("See at Target") and never repeat the price, because the list price is usually the brand's, not that store's, and `check-site` warns when a price is over 120 days old. Prices stay out of the JSON-LD. `addOns` feed the add-it-up calculator and follow the same rules.

K. **"No" needs a reason.** A yes/no spec is `false` only when a source says so, or when the maker's own list (carry positions, bed conversions) leaves it out, and then the note says that. Otherwise leave it blank. One exception (Caitlyn, Dec 30, 2026): a bassinet whose maker never mentions folding is `foldsForTravel: false`, and the note says it's assumed. The same goes for wagon features (Caitlyn, Dec 31, 2026): if the maker's page never mentions a car seat adapter, bassinet, rain cover, recline and so on, it's an assumed no, set at the bottom of `data-src/wagons_1.py`. Read the page first. Never assume it for a safety standard or a warranty: leave those blank.

L. **Weight is the base product.** (Caitlyn, Dec 29, 2026.) `weightLb` on a stroller is the stroller with its main seat, never with accessories like a bassinet or cup holder. `weightDoubleLb` is the weight with two seats on a single-to-double, and the double strollers page shows that instead. Only fill it when the brand or a store states the two-seat weight, or the brand states both the stroller and the second seat (then the note says so). Never add up store numbers; leave it blank. An infant car seat's weight is the seat without the base, since nobody carries the base (Caitlyn, Dec 31, 2026): read a maker's plain "weight" that way, with no note, unless it says the base is included.

M. **What belongs in the newer categories.** (Caitlyn, Dec 31, 2026.) Travel cribs and playards are called "pack and play" in the copy. Baby monitors are camera and audio monitors only: no socks, clips or other wearables sold on their own. Wagons need kid seats and harnesses: no beach or garden wagons. No nursery chairs.

## House rules

These win over any installed skill. Third-party skills are written for general use; this file is written for these clients.

1. **Real business facts, from one place.** Name, address, phone and hours come only from `src/data/business.json` and must match the client's Google Business Profile exactly. Taste Skill's stand-ins (`.example` emails, no house numbers, OpenStreetMap links, no phone) are for demos and never ship. A missing fact becomes `[NEED: ...]`, which fails `npm run check:site` so it can't go live by accident.
2. **DESIGN.md and references win** over any palette, font pairing or layout a skill deals. If a skill's gate disagrees, follow DESIGN.md and note the override in the report.
3. **Quiet motion only.** Allowed: hover and press feedback, focus states, one hero entrance. Not allowed: video, autoplay, parallax, scroll-jacking, carousels, looping animation, shader or WebGL effects. Every motion has a `prefers-reduced-motion` rule in `global.css`. A local business is never classified as a tech site to unlock effects.
4. **Depth without motion.** Get layers from overlapping images and type, a real photography grid, a contrasting brand band, texture in color, and confident typography. This is where the effort goes.
5. **Practical first.** On a phone, the main action and the phone number are on the first screen. Address, hours and phone are on the home page and in the footer of every page. The contact form is short.
6. **Never invent claims.** No made-up prices, awards, years in business, reviews, testimonials or stats. Use only what the brief gives; ask for the rest.
7. **Content in data, not markup.** Anything the client might change (hours, services, FAQs, copy) lives in `src/data/` so the Keystatic editor can reach it.
8. **Real photos first.** The client's own photos beat any stand-in. Stand-ins get listed in the report as "client to replace". Images use `astro:assets` with width, height and real alt text.
9. **Copy sounds like this business, not like AI.** Write from the brief's customer language (phrases from reviews, DMs and the client's own words) and use some of it nearly verbatim. Concrete beats grand: say what they make, where, when and for whom. Never use these: nestled, elevate, seamless, unlock, unleash, "Welcome to...", "Whether you're X or Y", one-stop, look no further, delve, embark, tapestry, testament to, passionate about, we pride ourselves, cutting-edge, state-of-the-art, world-class, top-notch, curated, "Discover the...", "Experience the difference", your trusted partner. Also avoid reflex lists of three, stacked em dashes, rhetorical questions as headings, and headings that could sit on any competitor's site. `check-site` warns on these; rewrite rather than swap synonyms.
10. **Test core functionality, not content.** Checks exist to catch real breakage: the build fails, a page errors or scrolls sideways, a link or form goes nowhere, SEO basics go missing, a placeholder ships. Never write tests that assert specific copy, headings, prices or images. Those change all the time and are reviewed by eye in the screenshots. Don't add a test per bug or per page. Add a check only when a real break could come back silently, and make it structural (in `scripts/check-site.mjs`, fast, no browser) when you can.

## Which skill does what

| Job | Skill or agent |
| --- | --- |
| Fill the client brief | `product-marketing` |
| Write and polish page copy | `copywriting`, then `copy-editing` |
| Build pages and visual system | `design-taste-frontend` (Taste Skill), following DESIGN.md |
| Design critique and slop detection | `impeccable` (`critique`, `audit`, `detect`) |
| Interface rules (forms, focus, touch targets) | `web-design-guidelines` |
| Accessibility (WCAG 2.2 AA) | `accessibility` |
| What every small-business site needs | `site-essentials` |
| Conversion review | `cro` |
| Speed and quality | `web-quality-audit`, `core-web-vitals`, `performance`, `best-practices` |
| On-page, technical and local SEO, JSON-LD, GEO | `seo` agent |
| Read-only review with a ship verdict | `site-reviewer` agent |
| Something broke | `bug-fixer` agent |
| After launch, on the live URL | claude-seo: `/seo local`, `/seo maps`, `/seo audit` |

## Checks

**Shoot only what changed** (Caitlyn, Dec 30, 2026). Name the pages you touched: `npm run verify -- terms cribs/bloom-alma-grow`. With no names it shoots one page of each kind. `npm run verify:all` shoots every page: only before launch or after a sitewide design change.

`npm run verify` = type check + build + screenshots at 390, 768 and 1440 into `.claude/pipeline/screenshots/` (fails on sideways scroll and console errors) + `check-site` (titles, one h1, alt text, JSON-LD, placeholders, broken internal links, phone links, forms that send nowhere, sitemap, robots, generic-copy warnings). Look at the screenshots, not just the code. Nothing goes to an approval gate unless verify passes.

`npm run check:launch` runs the same checks with launch blockers (example.com, which also catches fixtures; no og.jpg; starter favicon) as failures. It must pass before going live. `check-site` also fails a page whose retailer link isn't `rel="sponsored"` or comes before the affiliate disclosure.

## Stack (Astro)

- Pages and components are `.astro` files and ship as plain HTML. The React pieces are `src/components/CategoryTable.tsx` (`client:visible`, server-rendered first) and `GearList.tsx` on `/list`.
- Shared styles: `src/styles/tokens.css` (from DESIGN.md) and `global.css`. Component styles stay scoped in the component.
- Data: products in `src/content/products/<category>/<slug>.json`, "best for" lists in `src/content/best/<slug>.json`, both validated by `src/content.config.ts`. Spec fields per category live in `src/lib/categories.ts`; helpers in `src/lib/catalog.ts`. Site facts in `src/data/site.json`. How to add a product: `docs/adding-products.md`.
- Layout fixtures: `src/content/fixtures/` holds made-up "Example" products. They load only with `MNG_FIXTURES=1` (e.g. `MNG_FIXTURES=1 npm run verify`) and never ship; `check:launch` fails on them.
- Views: a category can split into views (`views` in `categories.ts`), like `/strollers/single` and `/strollers/double`. A product can sit in more than one view (single-to-doubles are on both). The category page becomes a short hub; views share the `[category]/[slug]` route with product pages, and the build fails if a view slug matches a product slug.
- Starting order: tables open with the products in `src/data/start-order.json`, then the rest by `defaultSort`, with replaced and discontinued models last (`startOrder` in `catalog.ts`). It's a rough guess at what people know (Caitlyn, Dec 30, 2026), so the site never calls it popularity or a ranking. No column shows as sorted until someone clicks one. The build fails on a slug that doesn't exist.
- Table columns: a column that's blank for more than half the products on the page starts hidden, behind "Show all stats" (Caitlyn, Dec 30, 2026). It's worked out from the data, so a column appears by itself once enough products have it. Hidden columns are still in the HTML. A column being filtered or sorted on always shows, and filtered ones move next to the name.
- Wide tables can be dragged sideways with a mouse (Caitlyn, Jan 2, 2027): `src/lib/dragScroll.ts`, used by `CategoryTable.tsx` and `GearList.tsx`. Use it on any new table that scrolls sideways.
- Column labels stay at the top of the screen on wide screens: `CategoryTable.tsx` keeps a copy of the header row (`ct-pin`), because the table scrolls sideways in its own box.
- Filters: every table column has a filter in the "All filters" panel (ranges for numbers, max L/W/H for sizes, yes/no for features, word search for text). It opens with eight; the rest are behind "more filters". Quick-filter chips come from `filters` in `categories.ts`; a chip every product passes is hidden. A product with a blank spec counts as "unknown", never as a silent no, unless the spec doesn't apply to it (`only`, `unless`).
- Sizes with `anyWay` (folded strollers and high chairs) show the longest side first everywhere, because makers list the sides in different orders, and the filter tries them every way round. The data keeps the maker's order, and the product page says what it was.
- Phone sort menu: `sorts` in `categories.ts`. Price is added to every category.
- Starting ages: the stroller tables show a short version from `src/data/short-ages.json`, keyed by the exact `ageRange` wording. Add a line there for new wording; until then the table shows the full text. The product page always has the full wording.
- Bars on product pages: each headline number shows where it sits between the lowest and highest in its own group (doubles against doubles, infant seats against infant seats). Specs with no value are one "Not found yet" line under the sheet, not rows of dashes.
- Search: the box in the header (`SiteSearch.astro`) and `/search`. The index is `src/pages/search.json.ts`, built from the same data as the pages, so new products, lists, comparisons and fit pages show up by themselves; a new kind of page needs a few lines there. Ranking is in `src/lib/search.ts` and runs in the browser. The header has no category links.
- A category stays completely off the site until it has 15 products (`MIN_CATEGORY_SIZE` in `catalog.ts`; Caitlyn, Dec 31, 2026). `MNG_FIXTURES=1` shows small ones, for checking layouts.
- Home page buttons over the picture: five categories plus "See all", set by `heroCategories` in `src/data/home.json` (Caitlyn, Dec 31, 2026). "See all" jumps to the category tiles, which list every category.
- A recall in another country with no US recall goes in `recall.abroad` and shows as a note; the product stays listed (Caitlyn, Dec 31, 2026).
- The footer and the empty search box only link categories that are live, and a "best for" list only builds with 5+ non-recalled matches.
- Fonts: Solway (500 only, no italic) and DM Sans from `@fontsource` packages, registered with Astro's local font provider in `astro.config.mjs`. No font CDN.
- Google titles (Caitlyn, Dec 31, 2026): they use the words people search, so they differ from the page headings. Products: `src/lib/titles.ts`, which only names specs the page has. Categories, views and "best for" lists: `searchTitle`, 41 characters at most.
- URLs have no trailing slash and pages build as `page.html`. Link to `/strollers`, never `/strollers/`.
- Product suggestions: `src/components/SuggestProduct.astro` under every category table, a Netlify form named `add-product` that lands on `/thanks`. The page promises 48 hours. Form detection and the notification email are set in the Netlify dashboard.
- Analytics: Plausible, on when `PUBLIC_PLAUSIBLE_DOMAIN` is set in Netlify. Store button clicks are tracked as `check_price`.
- Hosting: GitHub repo deployed by Netlify (`netlify.toml`).
- Only make a head-to-head for products people search for (Caitlyn, Jan 1, 2027): check that Google suggests the pair, or both products, when you type "<product> vs".
- Head-to-heads: `/compare/<slug>`, one JSON file each in `src/content/compare/`, built by `src/lib/compare.ts`. Numbers in the copy are tokens (`{a.weightLb}`, `{gap.setup.two}`) filled from the specs. "Look at this one if" lines never name a winner, and a `check` fails the build when the numbers stop backing the line up. A product with an open recall takes its pages down.
- Car seat fit: `/compatible-with/<slug>`, one JSON file each in `src/content/compatible/`, built by `src/lib/compatible.ts`. Every match has a source, and the stroller maker's own list comes before a store's. `models` holds only the models the source names; leave it out when it names none. Never infer a fit from "uses the same adapter". Recalled adapters go in `caution`.
- Registry checklist: `/registry`. Copy in `src/data/registry.json`, numbers worked out from the product data in `src/lib/registry.ts`. The build fails if a product stops saying what a timeline row quotes; update the JSON when that happens. The checklist's picks save in the visitor's own browser (`localStorage`, key `mng-registry`, keyed by item id and product URL) and are never sent anywhere; the privacy page says so.
- Comparing a few in a table: "Just my hearts" in the quick filters shrinks a category table to the hearted products and tints what differs (Caitlyn, Jan 2, 2027). Hearts are the only way to pick products, so don't add a separate compare checkbox.
- Saved list: hearts (`SaveButton.astro`, and `Heart` in `CategoryTable.tsx`) save up to 30 products (`MAX_SAVED` in `src/lib/saved.ts`; links, emails and printouts carry 12 at a time, `MAX_SHARE`; Caitlyn, Jan 2, 2027) in the visitor's browser (`localStorage`, key `mng-list`). `/list` shows them as cards or a table, and share links carry the items after the `#`, so nothing reaches a server. The list and the registry printout read `/gear.json` (`src/lib/gear.ts`), which uses the same six specs as the phone cards. Emails and PDFs link only to our own pages: Amazon doesn't allow affiliate links in either, so store buttons are hidden in print. No accounts (Caitlyn, Dec 30, 2026).
- Weekly recall check: `scripts/recall-check.mjs`, run every Monday by `.github/workflows/recall-check.yml`. It compares new CPSC and NHTSA recalls with the products and opens a GitHub issue (label `recall-check`) for each possible match, or if the check fails. It never edits the site: confirm the match, then update `recall` on the product. "How we get our numbers" promises this weekly check, so change that page if the schedule changes. It doesn't cover investigations.
- Pinterest pins: `src/data/pins.json` feeds one RSS feed per board through `netlify/functions/pin-feed.ts`. How it works: `docs/pins.md`.
