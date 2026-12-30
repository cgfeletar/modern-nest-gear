# Check these yourself

Products where the brand's own page couldn't be reached, didn't list a spec, or contradicts itself. Each item says what to look at and where. When you fix one, edit the product file in `src/content/products/strollers/<slug>.json` (or ask Claude to), then tick it off here.

**The rule:** the brand is the source of truth. If the brand lists a number, use it, even if every store says something else. A "sources disagree" note only appears when the brand says nothing and the stores disagree.

Last updated: Dec 30, 2026

---

# Strollers

Checked against the brands' own US pages, manuals and help centers on Dec 30, 2026. A ticked item needs nothing else. An open item says what's left: **To do** is an edit to the product file, **Ask** needs an answer from the brand, **Decide** is your call.

## Joolz

### Joolz Aer2 (`joolz-aer2`)
Joolz's US page is https://www.joolz.com/us/en/strollers/440200-M.html (loaded Dec 30). It lists nearly everything we took from stores.
- [ ] **Brand link.** Ours goes to the joolz.com home page. **To do:** swap `productUrl` to the page above.
- [x] **Weight.** Joolz says 14.3 lb, which is what we show.
- [ ] **Wheels and warranty.** Joolz confirms 5.7 in front, 6.1 in rear, and 2 years or 10 if registered within 6 months. **To do:** swap the sources from Target and Babylist to Joolz's page.
- [ ] **Folded and unfolded size.** Joolz's page says 20.87 × 17.32 × 9.06 in folded and 33.46 × 17.72 × 42.13 in unfolded (length, width, height). Its manual says 20.9 × 17.5 × 9.3 and 33.5 × 17.5 × 41.9. We show Target's 20.9 × 17.3 × 9.2 and 33.5 × 17.7 × 41.9. **To do:** use the product page's numbers and note the manual's.
- [ ] **Basket.** The manual says 8 kg / 17 lb, which we show. The US page's spec table says 4 lb, which looks like a typo, but our rule on limits is to show the lower number. **Ask** Joolz, then **decide**.

## Mockingbird

### Single-to-Double 2.0 (`mockingbird-single-to-double-2`)
- [ ] **Brand link is dead.** The bassinet bundle page is a 404, and Mockingbird only has the 3.0 now (https://hellomockingbird.com/products/mockingbird-double-stroller). **Decide:** drop the link, or mark the 2.0 as an older version.
- [ ] **Weight and folded size.** Mockingbird's FAQ says about 27 lb as a single, 35 lb as a double, and 34 in tall × 25.5 in wide × 18 in deep folded. All match ours. The FAQ doesn't name a version. **To do:** swap the sources to https://hellomockingbird.com/pages/faq
- [ ] **Basket limit.** Mockingbird's FAQ and manual both say 25 lb, which we show. Our source is the dead bundle page, which other specs on the page cite too. **To do:** swap the basket source to the manual (https://air-original.imgix.net/760da96e-a763-4654-8f66-a14e76e8c159.pdf, page 3) and find new sources for the rest.
- [ ] **Wheel sizes.** Mockingbird says about 7 in front and 9.5 in rear, without naming a version (https://help.hellomockingbird.com/what-are-the-mockingbird-stroller-wheel-sizes-Bk22swfkWe). **Ask** Mockingbird if that covers the 2.0, then add them.
- [ ] **Handlebar.** Six positions, still no low and high. The FAQ gives one height, 40 in from wheels to handlebar. **Ask** Mockingbird for the range.

## Baby Jogger

### City Tour 2 (`baby-jogger-city-tour-2`)
- [x] **Newborn use.** Baby Jogger says from birth to 45 lb.
- [x] **Handlebar.** Baby Jogger says 39.5 in, which is what we show.
- [ ] **Folded size.** Baby Jogger's US help center says 21.6 × 16.9 × 6.8 in (length, width, height). We show 23.4 × 19.5 × 7.5 from Baby Jogger Australia. **To do:** switch to the US numbers: https://help.babyjogger.com/s/article/CITY-TOUR-2-SPECIFICATIONS
- [ ] **Brand link is dead.** Our page comes up blank. The only single City Tour 2 page that loads is the Eco version: https://www.babyjogger.com/strollers/shop-all-strollers/compact-and-lightweight/city-tour-2/city-tour-2-eco-stroller/SAP_2205373.html. **Decide:** link the Eco or drop the link.

### City Mini GT2 Double (`baby-jogger-city-mini-gt2-double`)
- [ ] **Car seat fit.** We say most Britax, Cybex, Graco and Maxi-Cosi, from Babylist. Baby Jogger's April 2026 chart says no Britax and no Chicco. It lists Baby Jogger, Graco, Cybex, Maxi-Cosi and some Nuna PIPA seats, all with an adapter and only with the canopy off. **To do:** take Britax off, add the canopy rule, and use the chart as the source: https://s7d1.scene7.com/is/content/NewellBrands/bbj_stroller_ics_compatibility_chart_apr_2026pdf
- [ ] **Brand link is dead.** Our page comes up blank. **To do:** swap `productUrl` to https://www.babyjogger.com/strollers/shop-all-strollers/double-strollers/city-mini-gt2-double-stroller/SP_291459.html (loaded Dec 30).
- [ ] **Weight and handlebar height.** Neither is on Baby Jogger's US page or in the manual. It only says the handlebar adjusts. Weight stays at Babylist's 36.5 lb and the handlebar stays blank. **Ask** Baby Jogger for both.

## Bugaboo

The US pages loaded in Chrome on Dec 30, so these were checked there.

### Butterfly 2 (`bugaboo-butterfly-2`)
- [x] **Recline.** Settled Dec 28: Bugaboo says lay-flat, so we do too. The US site only has the Butterfly 2 Plus now, and its page uses the same words.
- [x] **Warranty.** Bugaboo says an extended 4-year warranty on all new strollers.

### Dragonfly (`bugaboo-dragonfly`)
- [ ] **Brand link is dead.** The US site only has the Dragonfly Plus now. **Decide:** link one of Bugaboo's European Dragonfly pages, or drop the link.
- [x] **Wheels and age range.** No US page for this model is left to check, so these stay with Bugaboo's Belgian and French pages. The US Dragonfly Plus page lists the same 7 in and 8.5 in wheels and 0 to 48 months.

### Fox 5 (`bugaboo-fox-5`)
- [x] **Wheels and seat limit.** Bugaboo's US page says 8.5 in, 12 in and 50 lb, which is what we show.
- [ ] **Brand link.** Ours is a support page. **To do:** swap `productUrl` to https://www.bugaboo.com/us-en/strollers/bugaboo-fox-5/bugaboo-fox-5-2-in-1-stroller-PM006095.html (loaded Dec 30).

### Donkey 6 (`bugaboo-donkey-6`)
- [x] **Brand link and weight.** We already link the US page, and it says 33.7 lb with the seat.
- [ ] **Size order.** Bugaboo gives 22 × 24.2 × 35.4 in folded and 34.2 × 23.6 × 43.7 in unfolded. The only number it labels is the 23.6 in single width. We show the folded size as 35.4 × 24.2 × 22, and Bugaboo doesn't back that order. **To do:** note that Bugaboo doesn't label them. **Ask** Bugaboo which is which.

### Kangaroo (`bugaboo-kangaroo`)
- [x] **Weight.** Bugaboo says 28.77 lb fully assembled. All Kangaroo sizes now come from Bugaboo.
- [x] **Handlebar.** Bugaboo says 38.9 to 42.5 in, which is what we show.

## Cybex

### Gazelle S (`cybex-gazelle-s`)
- [ ] **Older version.** Our numbers match Cybex's page for the original. The current one is a separate product, the Gazelle S 2: 28.4 lb, folded 12.6 L × 25.4 W × 29.3 H in, unfolded 36.6 to 41.7 L × 25.4 W × 39.4 to 43.3 H in (https://www.cybex-online.com/en/us/p/st-go-gazelle-s-3.html). **Decide:** add the S 2 next to this one, or switch to it.

## Nuna

### DEMI next (`nuna-demi-next`)
- [ ] **Height.** Nuna now says 49 in on the product page, both travel system pages and the FAQ. The 43.5 in we show is what Nuna lists for the older DEMI grow. **To do:** change it to 49 in. Sources: https://nunababy.com/usa/demi-next-stroller and https://usasupport.nunababy.com/hc/en-us/articles/55996237237908-DEMI-NEXT-FAQ
- [ ] **Basket limit.** Three Nuna numbers: 20 lb in an older manual hosted by a store (we show this), 22 lb on the product page and 30 lb in the current US manual (https://dl.nunababy.eu/Instruction_Manual/US/DEMI-next/Nuna_DEMInext_UserManual_US.pdf). We keep the lowest. **To do:** note the other two. **Ask** Nuna.

## Graco

### Modes Nest (`graco-modes-nest`)
Both are on https://www.gracobaby.com/shop/strollers/full-size-strollers/modes-nest-stroller/SP_1961558.html
- [ ] **Weight.** Graco says 21.96 lb for the stroller. We show 23 from Babylist. **To do:** switch to Graco's.
- [ ] **Size.** Graco lists 38.07 in deep, 26.77 in wide and 41.85 in high. **To do:** add that as the unfolded size. The folded size isn't on the page or in the manual. **Ask** Graco.

### Ready2Grow 2.0 (`graco-ready2grow-2`)
- [ ] **Folded size and rear wheel.** Not on Graco's page, which links no manual. Both stay blank. **Ask** Graco.

## Thule

### Shine (`thule-shine`)
- [ ] **Gone from Thule's US site.** Our link now lands on Thule's list of travel strollers. That's also the only "Check price" link. **Decide:** mark it Discontinued and drop the button?
- [ ] **Basket.** Thule's US news page confirms 22 lb. **To do:** swap the source from the Australian page to https://www.thule.com/en-us/news/thule-shine-the-comfortable-and-compact-city-stroller
- [ ] **Weight and wheel size.** Neither is in the manual or on a US page. Weight stays at 21.6 lb from Thule Australia, and wheel size stays blank. **Ask** Thule.

## Joovy

### Zoom 360 Ultralight (`joovy-zoom-360-ultralight`)
- [ ] **Seat width, seat back and recline angle.** Not on Joovy's page or in the manual, which only say "multi-position recline". They stay with Joovy support's answers on Target. **Ask** Joovy if you want a better source.

## Stokke

### YOYO3 (`stokke-yoyo3`)
- [ ] **Unfolded size.** Not on Stokke's US page, in the US manual or in the help center. We show 33.9 × 17.3 × 41.7 in, from a Singapore store that labels 41.7 as the height. **Ask** Stokke.

## gb

### Pockit+ All-City (`gb-pockit-plus-all-city`)
- [ ] **Folded and unfolded size.** gb-online.com wouldn't load on several tries, so both still come from Pottery Barn Kids. Try it yourself: https://gb-online.com/en-us/strollers/pockit-all-city/functions

## Evenflo

### Pivot Xpand (`evenflo-pivot-xpand`)
- [ ] **Which version?** Evenflo still says 30.70 lb, which we show, but our link now lands on the Pivot Xpand NXT (https://www.evenflo.com/products/pivot-xpand-nxt-stroller). **Ask** Evenflo if the NXT replaced it, then **decide** whether to rename the page.

# Car seats

Checked against the brands' own pages and manuals on Dec 29, 2026. What's left is below.

## Britax

### Willow S (`britax-willow-s`)
- [ ] **Carrier weight.** Britax's travel system page says 9.2 lb, its December 2025 comparison chart says under 9 lb. We show 9.2 with a note. Ask Britax.

### Highpoint (`britax-highpoint`)
- [ ] **Width.** The 21.5 in is from Baby Cubby. Britax lists 16 × 21 × 27.5 in without saying which is the width, and its manual doesn't give one. The only 21.5 on Britax's page is the seated shoulder height. Ask Britax.

### Poplar (`britax-poplar`)
- [x] **Forward-facing range.** The current user guide says 30 to 65 lb and 35 to 49 in. Older Poplar guides say 22 to 65 lb, so the page tells people to go by their label.

## Clek

### Oobr (`clek-oobr`)
- [ ] **Overall depth and height.** Clek gives only the 20 in width with the cup holder on, plus sizes for parts of the seat. The July 2025 manual has none either. Size is blank. Ask Clek.

## Diono

### Radian 3QXT (not listed)
- [ ] Diono's US site no longer sells it, but its manual is still under "Current Product Manuals" and Diono doesn't say "discontinued". Left off.

### Radian 3R Max (`diono-radian-3r-max`)
- [ ] **Store link.** The only US seller we found is Diono. Add a store if one turns up.

## Graco

### SnugRide SnugFit 35 DLX (`graco-snugride-snugfit-35-dlx`)
- [ ] **Name.** Graco dropped the "35" and now says 4 to 30 lb (it was 35). We show 30 with a note about older seats. Decide whether to rename the page to SnugFit DLX or keep it as the older version. Also check which one Target and Babylist are selling.

### TurboBooster 2.0 (`graco-turbobooster-2-0`)
- [ ] **Depth.** Graco's page lists "Product Depth" 9.09 in and "Car Seat Depth" 15 in. We show 9.09. Decide which one helps parents more.

## Nuna

### RAVA (`nuna-rava`)
- [x] Size and weight (16 × 19 × 25 in, 27.9 lb) confirmed on Nuna's US page, Dec 29.
- [ ] **Brand page is gone.** Nuna took the RAVA off its US site, so the brand link goes to the manual. Size, weight, headrest, frame, inserts and FAA still cite the old page. Decide whether to mark it Discontinued.

## Cybex

### Aton G2 (`cybex-aton-g2`)
- [ ] Cybex lists "Weight 9 lbs" without saying whether that's the carrier. We show it as carrier weight, the way Babylist does. Base weight isn't listed, and the manual gives neither. Ask Cybex.

# Carriers

Checked against the brands' own US pages, manuals and help centers on Dec 30, 2026. A ticked item needs nothing else. An open item says what's left: **To do** is an edit to the product file, **Ask** needs an answer from the brand.

## Links that aren't product pages

These brands give each color its own page, so each link below is one color that was in stock. All five loaded on Dec 30.

- [ ] **LÍLLÉbaby Complete All Seasons** (`lillebaby-complete-all-seasons`): link is the Complete All Seasons collection page. **To do:** swap `productUrl` to https://www.lillebaby.com/products/lillebaby-complete-all-seasons-in-black
- [ ] **Baby K'tan Original** (`baby-ktan-original`): the current link (babyktan.com/hip) now redirects to Baby K'tan's FAQ. **To do:** swap `productUrl` to https://babyktan.com/products/baby-ktan-original-baby-wrap-carrier-infant-and-child-sling-simple-wrap-holder-for-babywearing-no-rings-or-buckles-carry-newborn-up-to-35-lbs, and swap the same old link where it's the source for weight range, positions and fabric. The new page confirms 8 to 35 lb and 5 positions. For fabric it says cotton with a one-way stretch, but not "100%" or "jersey knit".
- [ ] **Solly Baby Wrap** (`solly-baby-wrap`): link is the wraps collection page. **To do:** swap `productUrl` to https://sollybaby.com/products/wrap-carrier-black
- [ ] **Artipoppe Zeitgeist** (`artipoppe-zeitgeist`): link is Artipoppe's size guide. **To do:** swap `productUrl` to https://shop.artipoppe.com/us/947-zeitgeist-denim (Denim Classic). Every design is at https://shop.artipoppe.com/us/baby-carrier/ if you'd rather link to all of them.
- [ ] **WildBird Linen Ring Sling** (`wildbird-ring-sling`): link is WildBird's slings collection page. **To do:** swap `productUrl` to https://wildbird.co/products/sparrow-ring-sling

## Specs from stores, not the brand

### Ergobaby Omni Deluxe and Omni Lite (`ergobaby-omni-deluxe`, `ergobaby-omni-lite`)
- [x] **Waist range.** Ergobaby's help center says 26 to 55 in for all its carriers, which is what we show for both (https://help.ergobaby.com/hc/en-us/articles/47788756996635-What-Is-the-weight-and-size-range-for-the-Omni-Deluxe-Carrier).
- [ ] **Omni Lite fabric.** We say 100% polyester mesh. Ergobaby's page now lists mesh, cotton (100% cotton) and linen (55% linen, 45% cotton). **To do:** add them to `fabric` and check that the summary's "all mesh" still holds.

### BabyBjörn Harmony and Mini (`babybjorn-harmony`, `babybjorn-mini`)
- [ ] **Carrier weights.** Not on BabyBjörn's product pages, FAQ or US manuals, so 1.5 lb (Harmony) and 1.74 lb (Mini) still come from Babylist. Bloomingdale's lists the Mini at 1 lb. **Ask** BabyBjörn for both.
- [ ] **Mini weight limit.** The product page says 24 lb. The US manual says 25 lb on page 12 (https://a.storyblok.com/f/187315/x/0301cfadea/2676a-bc-mini_om_us_print.pdf). We show 24, the lower one. **To do:** note the 25. **Ask** BabyBjörn which is right.
- [ ] **Harmony height limit.** The product page says 39 in. The US manual says 40 in on page 4 (https://a.storyblok.com/f/187315/x/2490ac18d1/bc-harmony-om-us-v7-202411_lr.pdf). We show 39, the lower one. **To do:** note the 40. **Ask** BabyBjörn which is right.
- [ ] **Harmony facing-out limit.** The same page of the manual caps facing out at 26 lb. We don't show that. **To do:** add it to the `facingOutFrom` note.

### Tula Original and Explore (`tula-original`, `tula-explore`)
Tula lists measurements for both at https://help.babytula.com/hc/en-us/articles/53063813071515-What-are-the-measurements-of-all-of-your-products
- [ ] **Original weight.** Tula confirms 1.7 lb. **To do:** swap the source from Babylist to Tula.
- [ ] **Explore weight.** Tula says 1.7 lb, which settles Babylist's 1.7 or 3 lb. **To do:** fill in the blank with 1.7.
- [ ] **Waist, both.** Tula gives a 27 in padded belt plus about 30 in of webbing, about 57 in total. That matches our 27 to 57 in, but it's the length of the belt, not the waists it fits. **To do:** swap both sources to Tula and give the Explore the belt note the Original has. **Ask** Tula for the smallest and largest waist.
- [ ] **Explore IHDI listing.** Tula says IHDI acknowledges the Explore as hip-healthy. **To do:** swap the source from Babylist to https://help.babytula.com/hc/en-us/articles/53063802297243-Is-the-Explore-Carrier-acknowledged-as-hip-healthy-by-the-International-Hip-Dysplasia-Institute-IHDI
- [ ] **Explore facing-out minimum.** The product page and help center say 14 to 25 lb. The 2026 manual shows 15 to 25 lb on page 22 (https://cdn.shopify.com/s/files/1/0961/7358/8795/files/Re-Explore_IM_2026_update2-260730.pdf). We show 14. Our rule is to show the lower number on a limit, but on a minimum the higher one is stricter. Decide which to show, and **ask** Tula.

### LÍLLÉbaby Complete All Seasons (`lillebaby-complete-all-seasons`)
Everything here is on https://www.lillebaby.com/products/lillebaby-complete-all-seasons-in-black unless it says otherwise.
- [ ] **Positions, lumbar support, hood and hip-healthy.** LÍLLÉbaby confirms all four: 6 positions, structured lumbar support, a removable sun hood, and an IHDI hip-healthy rating. **To do:** swap the sources to LÍLLÉbaby's page.
- [ ] **No insert needed.** LÍLLÉbaby's FAQ says the Complete works from 7 lb without an infant pillow (https://www.lillebaby.com/pages/faq-contact). The product page says the fetal position does need one, sold separately. **To do:** swap the source and add that to the note.
- [ ] **Fabric.** We say 100% cotton. The product page says a cotton-poly blend, but the collection page's material filter says 100% solid cotton. **To do:** go with the product page and note the other. Check a real label if you can.

### Moby Classic Wrap (`moby-classic-wrap`)
- [ ] **Weight limit.** The product page says 8 to 33 lb. The manual says 8 to 35 lb on page 22 (https://cdn.shopify.com/s/files/1/0322/9443/7003/files/MOBY_WrapClassic_Instructions_web.pdf). We show 33, the lower one. **To do:** note the 35. **Ask** Moby which is right.
- [x] **Positions.** Moby's page says front or hip, which is what we show.
- [ ] **Size.** Moby confirms 16 ft long (192 in) but gives no width, so 22.25 in still comes from Target. **Ask** Moby for the width.
- [ ] **Carrier weight.** Not on Moby's page or in the manual, so 1.5 lb still comes from Target. **Ask** Moby.
- [ ] **IHDI listing.** Moby says its wraps are IHDI hip-healthy certified. **To do:** swap the source from Target to https://mobywrap.com/collections/moby-baby-wrap-carriers

### Solly Baby Wrap (`solly-baby-wrap`)
- [ ] **Age range.** We show newborn to 9 to 12 months, from Babylist. Solly's product page says 0 to 6 months. A Solly blog post says it often works through the first year and beyond, up to 25 lb (https://sollybaby.com/blogs/news/ask-morgan-tips-for-wearing-an-older-baby). **To do:** go with the product page and note the blog post. The summary's "for the first year" needs a look too.
- [ ] **Size.** Solly confirms about 5.5 yards long but gives no width, so 24 to 26 in still comes from Babylist. **To do:** swap the source for the length. **Ask** Solly for the width.
- [ ] **Positions.** Solly's FAQ rules out facing out and back carry, and the manual shows only front holds, facing in. Hip carry isn't mentioned. **To do:** swap the sources from Babylist to https://cdn.shopify.com/s/files/1/0218/6894/files/The_Wrap_Manual.pdf and add a "not one of the positions listed" note to hip carry.
- [x] **Hip-healthy.** Solly names IHDI on its product page, and we show yes.

### Artipoppe Zeitgeist (`artipoppe-zeitgeist`)
- [x] Artipoppe says facing in, facing out (from 6 months, with the included insert) and back.

### Tushbaby Hip Seat (`tushbaby-hip-seat`)
Everything here is on https://tushbaby.com/products/tushbaby
- [ ] **8 lb minimum.** Tushbaby's Compare Carriers table says 8 to 45 lb, which is what we show. **To do:** swap the source. Our current one (tushbaby.com/pages/baby) showed no specs on Dec 30.
- [ ] **Positions.** Tushbaby's FAQ lists the same four we show: feeding, face to face, side and facing out. **To do:** swap the source from manuals.plus.
- [x] **Carrier weight.** Tushbaby only says "under 1 lb", so it stays blank.
- [ ] **Facing-out age.** One FAQ answer says 6 months, another says around 4 to 6. We show 6. **To do:** note the other.

### WildBird Linen Ring Sling (`wildbird-ring-sling`)
- [x] **Weight range.** WildBird's weight limit guide says 7 to 35 lb, which is what we show. Its booklet says to talk to a healthcare practitioner if baby is under 8 lb (page 11, https://cdn.shopify.com/s/files/1/3040/7690/files/Ring_Sling_Instruction_Booklet.pdf).
- [ ] **IHDI listing.** WildBird's product page says IHDI acknowledges it as hip-healthy. **To do:** swap the source from Target to https://wildbird.co/products/sparrow-ring-sling
- [ ] **Carrier weight.** Not on WildBird's product page, FAQ or booklet, so 1 lb still comes from Target. **Ask** WildBird.
- [ ] **Back carry.** The product page says front or hip. The slings collection page says front, hip or back. We show no, matching the product page. **To do:** note the other. **Ask** WildBird.
- [ ] **Wearer sizes.** Our source (wildbird.co/products/sparrow-solid) is now a 404. **To do:** swap it to https://wildbird.co/products/sparrow-ring-sling, which has the same sizing.

## Not added yet
- [ ] **BabyBjörn Free:** BabyBjörn's page says it's discontinued in North America.
- [ ] **Ergobaby Omni Breeze and Embrace, Boba Wrap:** couldn't find a working product page on the brand's site.

# Bassinets

## Limits to check first
- [ ] **Baby Delight Beside Me Dreamer:** 20 or 30 lb? Baby Delight's Tan Sherpa page says 20 lb. The manual linked from both the Tan Sherpa and Charcoal Tweed pages says 30 lb and covers both. We show 20 and tell people to go by their label. Ask Baby Delight. Its page also says both 8 and 6 height positions; we show 6.
- [ ] **Maxi-Cosi Starling:** size and weight aren't on Maxi-Cosi's page or in the manual (checked Dec 29). Ask Maxi-Cosi.

## Specs from stores, not the brand
- [x] **Maxi-Cosi Iora:** Maxi-Cosi says 38.5 in deep, 26 in wide and 24 lb. It gives no height, so overall size is blank and those two show as the footprint.
- [ ] **Chicco Close to You:** mattress size (29.5 × 18 in) is Chicco's answer on Target. It isn't on Chicco's product page, its replacement mattress or sheet pages, or in the manual (checked Dec 29). Ask Chicco.
- [ ] **SNOO:** sound and motion levels. We show 5, from Babylist. Happiest Baby's product page says "4 levels of gradually increasing motion", though 5 also shows up on it, and its help center says 4. Its FDA page (https://www.happiestbaby.com/pages/fda) shows five button colors, counting the gentle blue baseline, which may explain both. **To do:** say 4 levels above a baseline, and use Happiest Baby as the source.
- [ ] **HALO 2-in-1 Bedside Sleeper:** HALO's page still lists 25.35 lb in the specs and 23.35 lb in an image (checked Dec 29). We show 25.35 with a note. Ask HALO.
- [ ] **HALO BassiNest 4.0 Air:** HALO's page still says beds up to 29 in in one place and 30 in in another, and the manual gives no number (checked Dec 29). Bed height stays blank. Ask HALO.

## Batch 2 (added Dec 6, 2026)
- [ ] **Stokke Snoozi, overnight sleep:** a Stokke support article (https://support.stokke.com/hc/en-us/articles/44500270396561-General-info-Stokke-Snoozi) calls it a daybed and doesn't recommend it as the main nighttime sleep spot. Ask Stokke, then decide whether it stays listed as a regular bassinet.
- [ ] **Nuna MIXX and SWIV & TRIV:** Nuna mentions ventilation panels, not mesh sides, and the manuals don't say what the sides are made of (checked Dec 29). "Mesh sides" stays blank for both. Ask Nuna.
- [ ] **Baby Delight Nova:** mattress size isn't on Baby Delight's page or in the manual, so it stays blank (checked Dec 29). Ask Baby Delight.

## Recalls
- [ ] No open CPSC recalls found for any of the 17 (checked Dec 6, 2026, by brand on CPSC's recall database). Consumer Reports has asked for a recall of the HALO BassiNest Flex, which we didn't add. Worth a look if it ever comes up.

## Not added yet
- [ ] **HALO BassiNest 3.0 and 3.0S:** HALO's site now lists the 4.0 instead.
- [ ] **Mika Micky Bedside Sleeper:** mikamicky.com now loads an unrelated server, so there's no brand page to source from. Stores also disagree on the limit (a manual summary says 25 lb, resale listings say 33 lb). If you find the real brand page or the manual, it can go in.

# Cribs

21 cribs as of Dec 6, 2026. The crib table gained five columns: interior size, crib weight, weight limit, "stop using when" and wheels.

Checked against the brands' own US pages, manuals and help centers on Dec 30, 2026. **Ready to add** means the brand answered it but the product file still needs the change. **Ask** means the brand doesn't say, or says two things. Page numbers come from the PDFs' text, so open the page before quoting one. Recalls and "Not added yet" weren't rechecked.

## Specs to check
- [ ] **IKEA SNIGLAR, ready to add:** 2 base heights, and one side comes off once the child can safely climb in and out. Both are under Product details on https://www.ikea.com/us/en/p/sniglar-crib-beech-50248541/. Use that as the product link and source too; the old "gulliver" address redirects there (same article, 502.485.41).
- [ ] **DaVinci Kalani, ready to add:** standard full-size crib mattress, at least 27 1/4 × 51 5/8 in. DaVinci's page says it "fits a standard full size mattress", and the manual (p. 9) gives the size: https://images.salsify.com/image/upload/s--MwOmNJeA--/fl_attachment/xcg6vnykfoogwqh2e9dr.pdf
- [x] **Babyletto Gelato Mini, mattress heights:** Babyletto's page still says 4. No change.
- [ ] **Babyletto Gelato Mini and Origami Mini, weight limit:** Babyletto disagrees with itself. The Gelato Mini page says 45 lb, which we show. Its help center says 30 lb for mini cribs, as a general guideline from 2020: https://support.babyletto.com/hc/en-us/articles/360056941494-What-is-the-weight-limit-for-your-products. Our rule for limits is to show the lower number and note the other, so this should be 30 lb with a note. Ask Babyletto which is right. (The Origami Mini page wasn't re-read on Dec 30.)
- [ ] **Babyletto Hudson and Lolly, ready to add:** stop using when the child begins to climb out or reaches 35 in.
  - Hudson manual, p. 21: https://images.salsify.com/image/upload/s--Kve8DK4x--/fl_attachment/pgvjbwtgh7bp7otmpljw.pdf
  - Lolly manual, p. 22: https://images.salsify.com/image/upload/s--kv1HR0pG--/fl_attachment/zkzzfuagzzdkxrijiodt.pdf

## Batch 2
- [ ] **Delta Children Essex, weight limit:** our page says 50 lb for "Crib and toddler bed". The two Delta booklets we read (A and F) give 50 lb for the toddler bed only (p. 36) and no crib limit. Delta's product page has no limit either. Booklets B, C and D weren't read. Change the note to toddler bed only, and ask Delta for the crib limit.
- [ ] **Delta Children Essex, ready to add:** link Delta's own booklet F in place of the manualzz.com copy. It also has the 35 in or climbing rule we already show (p. 26): https://cdn.shopify.com/s/files/1/0522/6912/1736/files/44007-W103150_F_-Essex4in1Crib_5cd55020-b9e0-44f2-8cc5-012d4ebc0f57.pdf
- [x] **Bloom Alma Grow, size:** Bloom's size page now names each crib and gives 39.5 × 25.5 × 36.6 in for the Alma Grow (https://www.bloombaby.com/pages/alma-cribs). The drawing on the product page shows those as length, width and height. No change.
- [ ] **Bloom Alma Grow, "stop using when":** blank on our page. A Bloom manual for model 10385 says climbing out or 35 in (p. 13), but it doesn't say whether it's for the US version, and Bloom's product page doesn't link to it. Ask Bloom: https://cdn.shopify.com/s/files/1/0741/5665/t/14/assets/839399932af4--10385-m002-04-alma-grow-IS-new-style-R1-web.pdf
- [ ] **Oeuf Sparrow and Classic, ready to add:** stop using when the child can climb out or reaches 35 in (p. 1 of both manuals).
  - Sparrow: https://cdn.shopify.com/s/files/1/1918/2975/files/AI_Sparrow_Crib_v4.pdf
  - Classic: https://cdn.shopify.com/s/files/1/1918/2975/files/AI__70603_RevA1_Classic_Crib_Sides_3CR001_-_wood_legs.pdf
- [ ] **Oeuf Sparrow and Classic, weight limit:** not on Oeuf's product pages, FAQ or manuals. Ask Oeuf.
- [ ] **Oeuf Classic, crib weight:** Oeuf lists the crib at 119 lb but the packed box at 113 lb, so one looks wrong. We show 119. Ask Oeuf.
- [ ] **Nursery Works Vetro, ready to add:** Nursery Works sells it direct ($9,000, "Ready to Ship" on Dec 30), so it can be a second store link next to Perigold: https://nurseryworks.net/products/vetro-crib

## Batch 3 (premium)
- [ ] **Stokke Sleepi Bed, ready to add:** stop using as a crib when the child can climb out or reaches 35 in (user guide, US section, p. 70; also linked under "How to use / Documents" on the product page): https://www.stokke.com/on/demandware.static/-/Sites-stokke-master-catalog/en_US/v1798612299298/documents/inriverdocuments/1054090%20Stokke%20Sleepi%20V3%20user%20guide%20-%20WEB.pdf
- [ ] **Stokke Sleepi Bed, weight limit:** Stokke's page and user guide (p. 37) both give 264 lb for the Bed, and neither says whether that's with all sides on. It still reads like a bed limit. Ask Stokke, and decide whether to show a dash until then.
- [ ] **Stokke Sleepi Bed, wheels:** Stokke's page disagrees with itself. The description says wheels are sold separately, and "What's included" ticks them. We show no wheels. Ask Stokke what's in the US box.
- [ ] **Stokke Sleepi Bed, GREENGUARD Gold:** we show yes, from Pottery Barn Kids. The badge on Stokke's US page says GREENGUARD, not Gold. Ask Stokke.
- [ ] **Stokke Sleepi Bed, ready to add:** Stokke's help center confirms the 4 base heights, so it can replace Albee Baby as the source: https://support.stokke.com/hc/en-us/articles/47107436452625-Commonly-requested-measurements
- Recall note from Dec 6: Stokke's 2007 recall was for Sleepi foam mattresses, not the crib.
- [ ] **Kalon Caravan, crib weight and weight limit:** neither is on Kalon's product page, tear sheet or manual, so both stay blank. The 50 lb on Modern Nursery's page is a store number. Ask Kalon.
- [ ] **Kalon Caravan, ready to add:** stop using once the child can climb out; the manual gives no height (pages aren't numbered): https://kalonstudios.com/wp-content/uploads/2023/04/Assembly-Booklet-Caravan.pdf
- [ ] **Kalon Caravan, ready to add:** the product link moved to https://kalonstudios.com/shop/caravan/caravan-crib/ (the old one redirects).
- [ ] **Ubabub Nifty Timber, dead brand link:** Babyletto's product page is a 404, and its search and manuals page only have the Nifty Clear (US0300), a different crib. None of our Nifty Timber specs can be checked against the brand now. Ask Babyletto if it's discontinued, then remove it or mark it.
- [ ] **Don't link to ubabub.com.** On Dec 30 it redirected to a sports streaming and betting site.
- Recall note from Dec 6: Kalon, Ubabub and the Otto had no CPSC recalls.

## Batch 4
- [x] **DaVinci Otto Mini and Charlie Folding Mini, "stop using when":** both manuals say climbing out or 35 in (Otto p. 24, Charlie p. 20), same as we show.
- [ ] **DaVinci Otto Mini, ready to add:** no wheels. The manual's parts list (p. 5) has legs and feet and no casters: https://images.salsify.com/image/upload/s--mlJ4d_bn--/fl_attachment/oqpkeywutxvres7anqpf.pdf
- [ ] **DaVinci Charlie Folding Mini, ready to add to the wheels note:** the manual (p. 16) says to remove the casters when baby can stand up: https://images.salsify.com/image/upload/s--QU5JVK6_--/fl_attachment/qn0memo0uslxjuezcxzd.pdf
- [ ] **DaVinci Charlie Folding Mini, folded size:** not on DaVinci's page, in the manual or in the help center. Ask DaVinci or measure one.
- [ ] **DaVinci Kalani Mini:** its old page now redirects to DaVinci's mini list, so it's likely discontinued. Not added.

## Recalls
- [ ] No open recalls. Three cribs show a past-recall note for older units, same as the strollers: IKEA SNIGLAR (model 60091931, 2005 to 2010), DaVinci Jenny Lind (made May to Dec 2012), Oeuf Sparrow (models 1SPCR to 5SPCR, 2007 to Jan 2014). A Munire "Essex" crib recall from 2008 is a different company, not Delta's Essex.
- [ ] Earlier note: no CPSC recalls for any of the first 6 current models (checked Dec 6, 2026). IKEA recalled an older SNIGLAR crib (model 60091931, sold 2005 to 2010) in 2011 for short mattress support bolts; the current crib has a different article number. DaVinci's 2015 crib recall covered the Reagan, Emily, Jamie and Jenny Lind, not the Kalani.

## Not added yet
- [ ] **Graco Benton 5-in-1:** Graco cribs are made and sold by Storkcraft, and Graco's own site doesn't list them. Specs would come from Target and Walmart only. Many reviews also say the toddler conversion parts aren't included.
- [ ] **Babyletto Sprout 4-in-1:** Babyletto's spec panel wouldn't load in my tools. Easy add once it's readable.
- [ ] **Bloom Alma Mini:** Bloom's text doesn't name its size, and retailers say 23 in tall while Bloom's size page lists 36 in. Skipped until that's clear.
- [ ] **Delta Children Riverside and Geneva:** both "No Longer Available" on Delta's site.
- [ ] **Babyletto Harlow, Oeuf Rhea, Nursery Works Luma:** brand pages didn't expose specs to my tools.
- [ ] **Charlie Crane KIMI and Ubabub Pod:** listed to European or Australian standards (KIMI is also rated from 6 months), so they don't fit a US crib table.
- [ ] **Stokke Sleepi Mini:** Stokke's comparison page lists odd numbers for it (a 264 lb max weight, "up until 6 months"), so it waits until the product page or manual can be checked.

# High chairs

## Batch 1 (Dec 7, 2026)
- [ ] **New fields:** high chairs now have two limits (as a high chair, and as a kid or adult chair), plus folds, wheels, tray included, converts to, material and GREENGUARD Gold. Size is width × depth × height.
- [ ] **Stokke Tripp Trapp:** Stokke disagrees with itself on age: the US product page says 6 to 50 months with the Baby Set, the US manual says until 36 months. We show the product page with a note. The US manual gives no weight limit with the Baby Set (its Australian section says 15 kg), so that's blank. Ask Stokke about both.
- [ ] **IKEA ANTILOP:** still blank after checking IKEA's page and its PDFs: chair weight (package weights only), harness points ("safety belt included") and whether the tray is dishwasher safe (IKEA only says to wipe it clean). Count the harness points and weigh one if you can.
- [ ] **Nuna ZAAZ:** can people still buy it? Nuna's US page says it's sold only at Pottery Barn Kids, and Pottery Barn Kids says "No Longer Available". Nuna doesn't call it discontinued, so status is blank. Decide whether to mark it discontinued. Strolleria's link went to its homepage, so it's gone.
- [ ] **Nuna ZAAZ limit:** the 220 lb is still from Pottery Barn Kids. Nuna's US page and US manual give no weight limit (its non-US page says 100 kg). Ask Nuna.
- [ ] **Lalo The Chair:** Lalo disagrees with itself on the high chair limit: 30 lb in the help center, 33 lb in the manual. We show 30 with a note. Ask Lalo which is right, and whether there's an upper age (Babylist says 3 years).
- [ ] **Lalo The Chair link:** the old product page now goes to Lalo's homepage, so our link is the help center. https://www.meetlalo.com/pages/the-chair still loads, but its Shop Now buttons go to the old page. Decide which to use.
- [ ] **Bugaboo Giraffe Complete:** Bugaboo gives 11 lb for both the Complete set and the chair on its own, so the full set's weight isn't clear. Its baby set page also says 30.1 in high with the baby set on, where the chair page says 33.5. Ask Bugaboo for the weight and height with the baby set and tray on.

## Recalls
- [ ] No open recalls. Three chairs show a past-recall note, same as strollers and cribs: IKEA ANTILOP (2012, buckle, chairs dated 0607 to 0911 with supplier 17389), Nuna ZAAZ (2016, arm bar, models HC-07 and HC-08) and Bugaboo Giraffe (June 2025, legs, sold May 2023 to April 2025, item codes 200008001 to 200008005). The Giraffe one is recent; tell me if you'd rather mark it as open.
- [ ] Peg Perego's 2025 Tatamia recall and Stokke's 2022 Clikk recall are different chairs.

## Not added yet
- [ ] **Peg Perego Siesta:** researched (23 lb, newborn to 45 lb, 9 heights, 5 recline positions, folds, wheels) but I couldn't find Peg Perego's own US page, and retailers don't label which number is width, depth or height. Easy add once the brand page turns up.

## Batch 2 (Dec 15, 2026)
- [ ] **Graco Blossom 6-in-1:** Graco's page still says "currently not available" but not discontinued (Dec 29). Check again later.
- [ ] **Chicco Polly:** no folded depth or height on Chicco's page or in the manual, only that it folds about 11 in wide.
- [ ] **Skip Hop EON:** the 13 lb chair weight is still from Macrobaby. Carter's page and the manual don't give one. Weigh one or ask Skip Hop.
- [ ] **Ingenuity SmartClean Trio Elite:** both Kids2 and Ingenuity list 35.04 in (W) × 22.44 in (L), wider than it is long, which reads odd for a high chair. We couldn't find the manual on either site. Measure one or ask Kids2, and get the chair weight too (neither page has it).

## Recalls (batch 2)
- [ ] No open recalls. Chicco recalled older Polly chairs in 2012 (model numbers like 00063803430070); the Polly here is item 79756, so it shows a past-recall note. Graco's high chair recalls (Table2Table 2018, Classic Wood, Harmony, Contempo) don't cover the Blossom. Skip Hop's high chair recalls (2018) were the Tuo, not the EON. No Ingenuity or Kids2 high chair recalls.

## Not added yet (batch 2)
- [ ] **Inglesina Fast Table Chair:** a hook-on chair (6 to 36 months, 37 lb, 4.2 lb), but I couldn't find Inglesina's own US page, only retailers.
- [ ] **Maxi-Cosi Minla and Keekaroo Height Right:** good retailer data, no brand page found yet.
- [ ] **OXO Tot and 4moms:** not researched yet; 4moms' high chair may be discontinued.

## Car seats added Dec 17, 2026

### Cybex Cloud T (`cybex-cloud-t`)
- [ ] **Weight.** Cybex lists "Weight 12 lbs" without saying whether that's the carrier. It's shown as the carrier weight with a note. We didn't find a weight in the manual. Ask Cybex, and get the base weight too.

### UPPAbaby Aria V2 (`uppababy-aria-v2`)
- [ ] **Base weight.** The product page says 12.8 lb; UPPAbaby's travel system page says 12.6 lb. We show 12.8 with a note.
- [ ] **Expiration.** The current manual (December 2026) says 10 years, the September 2025 one says 7. We show 10 and tell people to go by their label. Ask UPPAbaby which seats get which.

### Doona+ (`doona-plus`)
- [x] **Open NHTSA investigation, not a recall.** PE26005 (opened July 6, 2026), about carry handles separating on 2020 to 2024 Doona+ seats. Decided Dec 28: the product page shows it as a note and the seat stays in lists. Remove the `investigation` entry in `data-src/carseats_5.py` when NHTSA closes it.

### Nuna REVV (`nuna-revv`)
- [ ] **Rear-facing limit, look at this first.** We show 5 to 40 lb and up to 43 in, from the manual, and call the 30 lb and 34 in "Nuna's old product page". Nuna's US FAQ still says 30 lb and 34 in (Dec 30): https://usasupport.nunababy.com/hc/en-us/articles/12836164926735-REVV-Convertible-Car-Seat-FAQ. Our rule on limits is to show the lower number. **To do:** go back to 5 to 30 lb and 34 in, and note the manual's numbers. **Ask** Nuna which is right.
- [x] **Open NHTSA investigation, not a recall.** PE24-026 (opened October 24, 2024) covers harness complaints on the Rava, REVV and Exec. Was shown as a note on the page until it closed.
- [x] **PE24-026 is closed.** NHTSA closed it April 22, 2025 (https://static.nhtsa.gov/odi/inv/2024/INCLA-PE24026-61750.pdf). The closing document covers 2020 to 2022 RAVA seats and doesn't name the REVV, so the note came off the REVV page on Dec 28, 2026.
- [ ] **Width** isn't in Nuna's manual, and its US page is gone. Needs a real seat or an email to Nuna.
- [ ] **Not for sale anywhere we looked.** Nuna's page is a 404, and Babylist and Pottery Barn Kids both say "no longer available". The "Check price" button still goes to the dead Nuna page. OK to mark it Discontinued and drop the button?

### Britax One4Life ClickTight (`britax-one4life-clicktight`)
- [ ] **Width.** Britax lists 20.5 x 19.5 x 25 in without saying which is the width, so the width column is blank. We couldn't open the manual linked on the product page. Try that, or ask Britax.

### Chicco NextFit (`chicco-nextfit`)
- [ ] **Width and headrest positions.** Chicco lists 21 x 19 x 29.2 in without labels, and its pages said both 6 and 9 headrest positions. Those pages are gone and the manual gives neither.
- [ ] **Pages are gone.** Every Chicco NextFit page we tried is a 404, including the one behind "Check price". The size, weight, LATCH, harness and recline still cite them. OK to mark it Discontinued and drop the button?

## Car seat fit pages (Dec 29, 2026)

Checked again Dec 30. "Baby Jogger's chart" is its April 2026 car seat list: https://s7d1.scene7.com/is/content/NewellBrands/bbj_stroller_ics_compatibility_chart_apr_2026pdf

- [ ] **City Mini GT2 Double and Nuna PIPA.** Baby Jogger's chart says yes for the PIPA rx, Lite, Lite R, Lite LX and Lite RX, with adapter 2104669 and the canopy off. It says no for the original PIPA and the PIPA aire. The urbn and aire rx aren't on it. **To do:** add it to the PIPA page for the rx only, with the canopy note.
- [ ] **City Mini GT2 Double and Graco SnugRide.** Baby Jogger's chart confirms it, with adapter 2104668 and the canopy off. It also says the SnugRide fits the single GT2, and our note says it doesn't. **To do:** swap the source from Babylist, add the canopy rule and fix the note.
- [ ] **City Select 2.** Baby Jogger's chart says yes for the SnugRide (adapter 1967362), the KeyFit 30 and 35 (1967361) and the PIPA rx (2013551). We list only the KeyFit 30 on the KeyFit page. **To do:** add the KeyFit 35 and swap all three sources from Babylist. UPPAbaby isn't on the chart, so the Mesa match still rests on Babylist. **Ask** Baby Jogger about that one.
- [ ] **City Tour 2 and Graco SnugRide.** Baby Jogger's chart confirms it (adapter 2082703). **To do:** swap the source from Babylist.
- [ ] **BOB Revolution Flex 3.0 and Chicco KeyFit.** BOB's January 2025 chart says yes for the KeyFit 30 and 35, with adapter S12045900 (https://www.bobgear.com/carseatadapters, page 2). **To do:** add it to the KeyFit page.
- [x] **Bugaboo Donkey 6 and Chicco KeyFit.** Bugaboo's adapter page lists only Bugaboo, Maxi-Cosi and Nuna seats, so it stays off (https://www.bugaboo.com/us-en/accessories/adapters/bugaboo-donkey-6-car-seat-adapters---single-double-200074MI.html).
- [ ] **Bumbleride Indie Twin and Nuna PIPA.** Bumbleride's Clek, Maxi-Cosi, Cybex and Nuna adapter page lists the PIPA aire, aire rx, Lite, Lite R, Lite LX and Lite RX (https://bumbleride.com/products/indie-twin-car-seat-adapter-single-clek-maxi-cosi-cybex-nuna). It leaves out the PIPA and PIPA rx without saying why. **To do:** add the PIPA aire to our notes. **Ask** Bumbleride if the other two are ruled out.
- [ ] **Cybex Gazelle S adapters.** Cybex says car seat adapters are in the box, but not which kind. The adapter it sells on its own fits Cybex, Maxi-Cosi Mico 30 and Nuna PIPA seats (https://www.cybex-online.com/en/us/p/ac-go-adapter-cs-gazelle-s.html). **Ask** Cybex, or check a box.
