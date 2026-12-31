# Adding or updating a product

Read project rules A to D in `CLAUDE.md` first. The short version: every value has a source, nothing is estimated, and every product has a recall check.

1. **Find the sources.** Manufacturer spec page or manual first. A major retailer listing only for values the manufacturer doesn't publish. If a source lists metric only, store the value converted to inches or pounds to one decimal and add `"note": "Listed as 88 cm"` so the original stays traceable.
2. **Check recalls.** Search cpsc.gov/Recalls for the brand and model. Record the date in `recall.checkedAt`. An open recall needs `recall.url`. After that, the weekly check (`scripts/recall-check.mjs`) opens a GitHub issue when a new recall might cover it.
3. **Create the file** at `src/content/products/<category>/<brand-model>.json` (lowercase, dashes). Copy `src/content/products/strollers/thule-urban-glide-3.json` as a template. Spec keys must match the category's fields in `src/lib/categories.ts`; the build fails on an unknown key, a wrong type, or a missing source.
4. **Leave out anything you can't source.** A missing spec shows as a dash in the tables and in the "Not found yet" line on the product page. Never fill a gap from memory or a review site.
5. **Disagreements.** The brand wins. If the brand states the value, use it and record no conflict, whatever retailers say (the build fails otherwise). Only when the brand says nothing and retailers disagree, keep the clearest-labeled value and add the other to `conflicts` with its source. Anything you couldn't settle goes in `docs/check-these.md`.
   For limits (weight, height, age, basket), open the brand's manual PDF and link it with `manualUrl`. Manuals rarely give the product's own weight or size; the brand's product or support page usually does. `weightLb` never includes accessories (project rule L).
   For a stroller's `ageRange`, also add the wording to `src/data/short-ages.json` with a short starting age ("3 months+, birth with add-on"). Without it the table shows the full text.
6. **Summary.** One or two sentences in the brief's voice, from the specs only: no claims about how it rides, feels or holds up.
7. **Retailers.** The first retailer is the main store button ("See at Target"). Once Amazon Associates is approved, use tagged links.
8. **Run** `npm run verify -- <category>/<slug>` and look at the product page screenshot.

## Where the product data is written

Products are written as Python files in `data-src/` (one per batch, e.g. `bassinets_1.py`), then turned into the JSON files with:

```
cd data-src
python3 build.py strollers_[0-9].py strollers_x*.py carseats_*.py carriers_*.py bassinets_*.py
```

Each spec is `(value, sourceKey[, note[, asOf]])`. `priceUsd` must have `asOf` (`'YYYY-MM-DD'`). A source key of `'@includes'` means "the same source as this product's `includes` spec". Add-ons for the calculator are `addOns=[(name, price, sourceKey, asOf[, neededFor])]`; give `neededFor` only when the product can't do something it's sold for without it. The `*_z1_buyer_stats.py` files load last and hold the buyer stats added in December 2026. Edit the Python file, not the JSON, or the next build overwrites your change. `build.py` doesn't delete JSON for a product you remove; delete that file by hand.

## Versions

For popular models we list the latest version and the one before it as separate products (Caitlyn, Dec 2026). On the newer one, set `previousVersion='<older slug>'`: both pages then show the specs that differ, side by side. `status` is `Current`, `Newer version out` or `Discontinued`. An older version keeps its real name ("Vista V2"), its own sources and its own recall check. `retailers` can be empty only when the status is `Newer version out` or `Discontinued`; those products stay out of "best for" lists. When a newer version is on the site, the older page links to it, with a button when no store still sells the old one (Caitlyn, Dec 30, 2026). Only call something a replacement when the brand or a store says so. Set `productUrl=None` when the brand's page is gone.

## Investigations that aren't recalls

If NHTSA or CPSC has an open investigation into a product but no recall, add `investigation=dict(id=..., opened='YYYY-MM-DD', about='into ...', url=...)` to the product in its data file. The page shows it as a note and the product stays in "best for" lists. Link the agency's own document (for NHTSA, the opening resume PDF on static.nhtsa.gov). Remove the entry when the investigation closes.
