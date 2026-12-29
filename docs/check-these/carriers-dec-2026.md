# Carriers: check these (Dec 2026 batch)

Open questions from the 17 carriers added on Dec 27, 2026. The brand is the source of truth; these are spots where the brand was unclear, silent, or contradicted itself. Edit `data-src/carriers_dec.py`, then rebuild.

## Ergobaby Aerloom (`ergobaby-aerloom`)
- [x] Newborn mode threads the panel through the belt instead of using an insert. Ergobaby doesn't say "no insert needed", so `newbornNoInsert` is left out. Confirm and add. Done Dec 28: Ergobaby's comparison post says no insert needed.
- [ ] No waist range, wearer sizes, carrier weight, machine-wash or IHDI info on the page. Check the manual.

## Ergobaby Embrace (`ergobaby-embrace`)
- [ ] An IHDI logo is on the page, but no text says it is acknowledged as hip-healthy. Left out. Confirm.
- [ ] Back carry not mentioned (likely not supported). Left blank.

## Ergobaby Alta Hip Seat (`ergobaby-alta-hip-seat`)
- [ ] Page lists 4 named positions but also says "3 carry positions + 3 hip seat positions". `carryPositions` left out. Pick a number.
- [ ] IHDI logo with no text. `hipHealthy` left out.

## Ergobaby Upsie Sling (`ergobaby-upsie-sling`)
- [ ] Weight: spec section says 17 to 45 lb, the FAQ on the same page says 17 to 40 lb. Stored 17 to 45 with a note. Confirm which is right.
- [ ] Hood: shown in a comparison list but not in the specs. Left out.
- [ ] IHDI logo with no text. `hipHealthy` left out.

## Ergobaby Aura Wrap (`ergobaby-aura-wrap`)
- [ ] Fabric is only "Sustainable knit", no fiber content. Fabric length and width not listed. Fiber done Dec 28 (100% TENCEL Lyocell). Length and width still open.
- [ ] IHDI logo with no text. `hipHealthy` left out.

## Infantino Flip 4-in-1 (`infantino-flip-4-in-1`)
- [ ] Brand page has only weight, positions and the bib. Fabric, washing, age range, waist and carrier weight are missing; Target pages were blocked to us. Fill from the manual or a retailer.
- [ ] Recall: 2020 Infantino recall covered Go Forward, Flip Front2back and Up Close, not this model. Status set to none with a note.

## Beco Gemini (`beco-gemini`)
- [ ] Page mentions a "3D mesh panel" but the mesh version is sold as a separate "Cool Mesh" product. `meshPanel` left out for this cotton version.
- [ ] No carrier weight or warranty on the page.

## Nuna CUDL clik (`nuna-cudl-clik`)
- [ ] Has an integrated infant booster for babies under 4 months, so `newbornNoInsert` left out. Decide if the booster counts as an insert.
- [ ] Warranty terms are behind a link; not stored.

## Tula Kid Carrier (`tula-kid-carrier`)
- [ ] No waist range, carrier weight or IHDI info on the page.

## CYBEX Coya (`cybex-coya`)
- [ ] Waist range stored as 29.5 to 77.5 in, which CYBEX lists as the belt length including padding. Check whether that's the waist it fits.
- [ ] Carrier weight 2.2 lb is listed for the carrier folded into its crossbody bag. Confirm it's the carrier's own weight.
- [ ] Page says "hip-healthy" but doesn't name IHDI. Left out.

## LÍLLÉbaby Elevate (`lillebaby-elevate`)
- [ ] Waist: dimensions say 24 to 48 in, the copy says the waistband extends to 52 in. Stored 24 to 48 with a note. Confirm.
- [ ] Brand product data lists a weight of 2504 with no unit. Carrier weight left out.

## Boba Wrap (`boba-wrap`)
- [x] Boba says "from birth up to 35 pounds" with no minimum weight, so the weight range is left out (the field needs both ends). Find the minimum in the manual. Done Dec 28: Boba's page says from 7 lb.
- [ ] Width of the fabric not listed.

## Boba Bliss (`boba-bliss`)
- [ ] Carry positions not on the page. Check the manual.

## Moby Evolution Wrap (`moby-evolution-wrap`)
- [ ] mobywrap.com wouldn't load, so every spec is from Target. Check against the Moby page and swap the sources.
- [ ] Target lists carrier weight as 0.02 oz, which can't be right. Left out.

## Sakura Bloom Basics Linen Ring Sling (`sakura-bloom-basics-ring-sling`)
- [ ] Page says "Certified hip-healthy" without naming IHDI. Left out.
- [ ] Sling weight shows only as unitless numbers (454 and 181) in the page data. Left out.
- [ ] Machine washable stored as no, from the care line "Hand wash cold". Confirm.

## Konny Flex (`konny-flex`)
- [ ] No age range or carry position count on the page. Facing out isn't mentioned.
- [ ] A mesh version exists per reviews; this entry is the SoftBreeze version.

## Konny Dual Support Hip Seat (`konny-dual-support-hip-seat`)
- [ ] Konny says "up to 44 lbs" with no minimum weight, so the weight range is left out. Find the minimum.
- [ ] Seat size given as "Width A 16.1 in, Width B 7.1 in" without saying what each is. Left out.
