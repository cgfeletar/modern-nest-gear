# Car seats: check these (Dec 27, 2026 batch)

13 new car seats in `data-src/carseats_6.py`. Each item says what to look at and where. Retailer links are the brand's own shop page for all 13; swap in a Target, Babylist or Amazon link when you have one.

## Maxi-Cosi Peri 180 (`maxi-cosi-peri-180`)
- [ ] **Carrier weight left out.** Maxi-Cosi says "just under 8 lbs" without canopy and inserts. That isn't an exact number, so the field is blank. Check the manual for an exact figure.
- [ ] **Base included left out.** The page lists a "stay-in-car base with LATCH connectors" as a feature but never says it's in the box (the base is also sold separately). Confirm and set `baseIncluded`.
- [ ] **No width, size, base weight, expiration or warranty length** on the product page. Check the manual.

## Nuna PIPA urbn (`nuna-pipa-urbn`)
- [ ] **No width, size, expiration, harness or recline details** on the Nuna page. Check the manual.
- [ ] **Retailer link.** It's sold only in travel systems, so the link goes to Nuna's PIPA urbn page. Decide whether to point at one travel system listing instead.

## Cosco Scenera Extend (`cosco-scenera-extend`)
- [ ] **No width, size, seat weight, expiration or recline count** on the Cosco page. Check the manual.
- [ ] **Install methods.** The page only names LATCH. The manual will list the seat belt install too; add it from there.

## Britax Galaxy360 Slim (`britax-galaxy360-slim`)
- [ ] **Width left out.** Britax says "the slim 17" design" and "slim 17" profile" but never calls 17 in the width. Confirm in the manual.
- [ ] **Rear-facing height left out.** The page says "up to 50 lbs and 49" rear facing" without saying 49 in is the height limit. Confirm in the manual.
- [ ] **Forward-facing height, seat weight, LATCH and FAA approval** aren't on the page. The weight ranges (5 to 50 lb rear-facing, 30 to 65 lb forward-facing) come from the Britax press release.

## Maxi-Cosi Emme 360 (`maxi-cosi-emme-360`)
- [ ] **LATCH.** The page talks about a belt lock-off and a connection cord but never mentions LATCH. Check the manual and set `latch`.
- [ ] **No width, size, seat weight, expiration or warranty length** on the page.

## Evenflo All4Stages Slim (`evenflo-all4stages-slim`)
- [ ] **Recline positions left out.** Evenflo says "four rear-facing recline and two forward-facing recline options", which may or may not be six separate positions. Check the manual.
- [ ] **Expiration.** Stored as 10 years from "can be used for up to 10 years". Confirm the manual says the same and whether it counts from manufacture.
- [ ] **LATCH and FAA approval** aren't on the page (certifications list FMVSS 213 only). Check the manual.

## Chicco OneFit ClearTex (`chicco-onefit-cleartex`)
- [ ] **Expiration, side impact and warranty** aren't on the page. Check the manual.

## Nuna EXEC next (`nuna-exec-next`)
- [ ] **Width.** Stored as 25 in, Nuna's width at the highest headrest position (17.4 in at the lowest). Decide whether the table should show the lowest-position width instead.
- [ ] **Recline positions left out.** Nuna lists "4 rear-facing and 4 forward-facing" angles. Check the manual for the total.
- [ ] **Possible NHTSA investigation.** `docs/check-these.md` says investigation PE24-026 covers the original Exec. I couldn't find PE24-026 on nhtsa.gov this round, and the EXEC next may not be included, so the recall note says nothing. Check nhtsa.gov and add a note if it applies.

## Graco Turn2Me (`graco-turn2me`)
- [ ] **Rear-facing height limit** isn't on the page (only "head at least 1 in below the headrest adjustment handle"). Check the manual.
- [ ] **Warranty and fabric** aren't on the page.

## Chicco GoFit Plus (`chicco-gofit-plus`)
- [ ] **Booster height range is inconsistent on Chicco's page.** The spec table says 44 to 57 in; the video section says 38 to 57 in. Only the 57 in max is stored, but check which minimum is right.
- [ ] **Expiration and FAA** aren't on the page.

## Clek Ozzi (`clek-ozzi`)
- [ ] **Size left out.** Clek lists depth and heights but not as L x W x H. Decide whether to build a size from them (15 in deep with connectors, 18 in wide, 5 in high at the front).

## Evenflo GoTime LX (`evenflo-gotime-lx`)
- [ ] **Install method and LATCH** aren't on the page. Check the manual.
- [ ] **Expiration** isn't on the page.

## Cybex Solution G2 (`cybex-solution-g2`)
- [ ] **Booster height range is inconsistent on Cybex's page.** Specs say 43.3 to 60 in; the FAQ says 38 to 60 in. Only the 60 in max is stored.
- [ ] **Warranty and headrest position count** aren't on the page.
