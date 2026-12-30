"""Dec 29, 2026: the Car seats list in docs/check-these.md, checked against the brands' own pages and manuals."""
CATEGORY = 'car-seats'
D = '2026-12-29'
BX = 'https://us.britax.com/shop/'
BXG = 'https://cdne1britaxus.azureedge.net/bri/uploads/user-guides-videos-and-comparison-charts/'
WS_MAN = BXG + 'User-Guides/P15000100_C-3_USER-GUIDE-WILLOW-S-ALPINE-US-compressed.pdf'
PO_MAN = BXG + 'User-Guides/P15154500_A-1_UG-POPLAR-SIP-US-compressed.pdf'
HP_MAN = BXG + 'User-Guides/P15054500_B-2_UG_HIGHPOINT_BOOSTER_US-213_MOD.pdf'
GR = 'https://www.gracobaby.com/shop/car-seats/'
S7 = 'https://s7d1.scene7.com/is/content/NewellBrands/'
SF_MAN = S7 + 'SnugFit_35_Elite_DLX_8BX02_8BX01_US_ENGpdf'
E4_MAN = S7 + '4ever_dlx_4-in-1_8ah405_nwl0001677298c_us_engpdf'
S3_MAN = S7 + 'slimfit_3_lx_8bz22_nwl0001670099b_us_engpdf'
TB_MAN = 'https://newellbrands.scene7.com/is/content/NewellRubbermaid/NWL0001455917C%20TurboBooster%202.0%20ENG'
E4 = GR + 'toddler-car-seats/all-in-one-car-seats/4ever-dlx-4-in-1-car-seat/SAP_2215505.html'
TB = GR + 'belt-positioning-booster-car-seats/turbobooster-2.0-highback-booster/SAP_2184597.html'
SF = GR + 'infant-car-seats/snugride-snugfit-dlx-infant-car-seat/SAP_2156211.html'
NF_MAN = 'https://www.chiccousa.com/on/demandware.static/-/Sites-Chicco-Library/default/dw9ce96dc4/manuals/IS0122.2E-NextFit-feb2017.pdf'
REVV_MAN = 'https://nunababy.com/media/catalog/product/N/u/Nuna_REVV_UserManual_US_ac2b.pdf'
RAVA_MAN = 'https://nunababy.com/media/catalog/product/N/u/Nuna_RAVA_UserManual_US_IM_001397A_a56b.pdf'
AACE_MAN = 'https://dl.nunababy.eu/Instruction_Manual/US/AACE/Nuna_AACE_UserManual_US.pdf'
MESA_MAN = 'https://back.uppababy.com/media/eb/4b/cc/1767623777/US-EN_1003-MSA_MesaV3Manual_251226.pdf'
ARIA_MAN = 'https://back.prod.uppababy.com/media/66/e6/6e/1796849846/US-EN_1002-ARI_AriaV2Manual_261208.pdf'
EV_MAN = 'https://images.salsify.com/image/upload/s--myHzG9Ty--/klavmxvsgjix7ravghtq.pdf'
DI = 'https://diono.com/products/radian-3r-max'
# Diono's US product page links to this copy, on its Canadian help center.
DI_MAN = 'https://dionoca.zendesk.com/hc/en-us/article_attachments/56385647922323'
MADE = 'From the date of manufacture'
HARNESS_AIR = 'With the harness, on forward-facing aircraft seats'
NO_AIR = "Not certified for aircraft: planes don't have shoulder belts"

PRODUCTS = {
 'diono-radian-3r-max': dict(
  name='Diono Radian 3R Max', brand='Diono', model='Radian 3R Max', subtype='All-in-one', lastChecked=D, recallChecked=D,
  summary="A 16.9 in wide all-in-one that folds up for travel. Rear-facing to 50 lb, forward-facing to 65, then a booster to 120.",
  productUrl=DI, manualUrl=DI_MAN, retailers=[{'name': 'Diono', 'url': DI}],
  sources=dict(pg=DI, man=DI_MAN, all='https://diono.com/collections/car-seats'),
  specs=dict(priceUsd=(239.99, 'pg', None, D), status=('Current', 'all'),
   widthIn=(16.9, 'pg'), dimsIn=([16.1, 16.9, 28.3], 'pg', 'Listed as seat depth 16.1, width 16.9, height 28.3 in'), weightLb=(24.5, 'pg'),
   rearFacingLb=([5, 50], 'man'), rearFacingMaxHeightIn=(44, 'man', 'From 18 in'),
   forwardFacingLb=([26.5, 65], 'man'), forwardFacingMaxHeightIn=(57, 'man', 'From 30 in'),
   boosterLb=([40, 120], 'man'), boosterMaxHeightIn=(57, 'man', 'From 40 in'),
   expirationYears=(10, 'man', 'From the date of purchase'), installMethods=('LATCH or the seat belt', 'pg'), latch=(True, 'pg'),
   faaApproved=(True, 'man', 'With the harness, not as a booster'), harnessPositions=(10, 'pg', 'Headrest positions'),
   frame=('Reinforced steel', 'pg'), sideImpact=('Safe+ Side Impact Management', 'pg'), coverWashable=(True, 'pg'),
   includes=('Two cup holders', 'pg'), warranty=('1 year limited', 'pg'))),
}

EXTRA = {
 'britax-willow-s': dict(productUrl=BX + 'car-seats/willow-s-clicktight-infant-car-seat', manualUrl=WS_MAN,
  sources=dict(pg=BX + 'car-seats/willow-s-clicktight-infant-car-seat', ts=BX + 'travel-systems/willow-s-brook-plus-travel-system', man=WS_MAN,
   ch=BXG + 'comparison-charts/US-Britax-RF-Car-Seat-Comparison-Chart-12.2025-compressed.pdf'),
  specs=dict(widthIn=(16.9, 'pg'), dimsIn=([28.1, 16.9, 24.11], 'pg'), carrierWeightLb=(9.2, 'ts', "Britax's comparison chart says under 9 lb"), baseWeightLb=(10.2, 'ts'),
   rearFacingLb=([4, 30], 'man'), rearFacingMaxHeightIn=(32, 'man', 'From 17 in'), expirationYears=(6, 'man'),
   faaApproved=(True, 'man', 'Carrier only, without the base'), reclinePositions=(4, 'ch'), antiRebound=(True, 'ch', 'Bar on the base'))),
 'britax-highpoint': dict(manualUrl=HP_MAN, sources=dict(man=HP_MAN), specs=dict(weightLb=(12, 'bh'), faaApproved=(False, 'man', NO_AIR))),
 'britax-poplar': dict(manualUrl=PO_MAN, sources=dict(man=PO_MAN),
  specs=dict(dimsIn=([20.5, 17, 23.5], 'bp', 'Britax lists 20.5 × 17 × 23.5 in and says which is the width, but not which is the height'), faaApproved=(True, 'man'))),
 'chicco-kidfit-cleartex-plus': dict(sources=dict(life='https://www.chiccousa.com/baby-talk/common-car-seat-questions-answered/'),
  specs=dict(expirationYears=(8, 'life', "From the date of manufacture. Chicco's number for all its boosters"))),
 'chicco-keyfit-35': dict(
  specs=dict(widthIn=(16.5, 'ck'), dimsIn=([28, 16.5, 24], 'ck'), carrierWeightLb=(10, 'ck'), baseWeightLb=(8.5, 'ck'), latch=(True, 'ck'),
   reclinePositions=(6, 'ck', 'On the base'))),
 'clek-foonf': dict(specs=dict(faaApproved=(True, 'cfp'))),
 'clek-fllo': dict(specs=dict(rearFacingLb=([14, 50], 'flp'), rearFacingMaxHeightIn=(43, 'flp', 'Rear-facing from 25 in'))),
 'evenflo-revolve360-slim': dict(manualUrl=EV_MAN, sources=dict(man=EV_MAN), specs=dict(latch=(True, 'man', 'For a child up to 35 lb'))),
 # Graco dropped "35" from the name and the limit. Its 4/20 manual says 35 lb, its 9/24 manual and product page say 30. Lower number shown (project rule A).
 'graco-snugride-snugfit-35-dlx': dict(productUrl=SF, manualUrl=SF_MAN,
  summary="Graco's popular infant seat: a 9.8 lb carrier, an anti-rebound bar on the base, and a click-in fit with Graco strollers. Graco now sells it as the SnugRide SnugFit DLX, without the 35.",
  sources=dict(pg=SF, man=SF_MAN, base=GR + 'infant-car-seat-bases/snugride-snugfit-infant-car-seat-base/SAP_2120612.html', cmp='https://www.gracobaby.com/infant-car-seat-comparison.html'),
  specs=dict(widthIn=(17.5, 'pg'), dimsIn=([27.5, 17.5, 25.5], 'pg', 'On the base'), carrierWeightLb=(9.8, 'cmp'),
   baseWeightLb=(7.54, 'base', "Graco's weight for the SnugFit base sold on its own"),
   rearFacingLb=([4, 30], 'pg', "Graco's 2020 manual, from when it was called the SnugFit 35, says 35 lb, so go by the label on your seat"),
   rearFacingMaxHeightIn=(32, 'pg', 'And head at least 1 in below the top of the seat'), expirationYears=(7, 'pg', MADE), reclinePositions=(5, 'pg'),
   latch=(True, 'pg'), antiRebound=(True, 'pg'), noRethread=(True, 'pg'), strollerCompat=('Clicks into Graco strollers', 'pg'))),
 'graco-4ever-dlx': dict(manualUrl=E4_MAN, sources=dict(pg=E4, man=E4_MAN),
  specs=dict(rearFacingLb=([4, 40], 'pg'), rearFacingMaxHeightIn=(49, 'man', 'And head at least 1 in below the headrest adjustment handle'),
   forwardFacingLb=([26.5, 65], 'pg'), forwardFacingMaxHeightIn=(49, 'pg'), boosterLb=([40, 100], 'pg', 'Highback; backless 40 to 120 lb'),
   boosterMaxHeightIn=(57, 'pg', 'From 43 in'), ageRange=('Booster modes at least 4 years old', 'pg'), expirationYears=(10, 'pg', MADE),
   installMethods=('InRight LATCH or seat belt', 'pg'), latch=(True, 'pg'), faaApproved=(True, 'man', HARNESS_AIR), reclinePositions=(6, 'pg'),
   harnessPositions=(10, 'pg', 'Headrest positions'))),
 'graco-turbobooster-2-0': dict(productUrl=TB, manualUrl=TB_MAN, sources=dict(pg=TB, man=TB_MAN),
  specs=dict(widthIn=(16.73, 'pg'), dimsIn=([9.09, 16.73, 29.39], 'pg', 'Listed as depth 9.09, width 16.73, height 29.39 in'), weightLb=(9.81, 'pg'),
   boosterLb=([40, 100], 'pg', 'With or without the back'), boosterMaxHeightIn=(57, 'pg', 'From 43 in, with or without the back'),
   ageRange=('At least 4 years; 43 to 57 in', 'pg'), expirationYears=(10, 'pg', MADE), installMethods=('Vehicle seat belt', 'man'),
   latch=(False, 'pg', 'The TurboBooster 2.0 LX version adds LATCH'), faaApproved=(False, 'man', NO_AIR))),
 'graco-slimfit3-lx': dict(manualUrl=S3_MAN, sources=dict(man=S3_MAN),
  specs=dict(rearFacingMaxHeightIn=(49, 'man', 'And head at least 1 in below the headrest adjustment handle'), faaApproved=(True, 'man', HARNESS_AIR))),
 # Nuna took the first RAVA and REVV off its US site, so these point at its manuals.
 'nuna-rava': dict(productUrl=RAVA_MAN, sources=dict(war='https://usasupport.nunababy.com/hc/en-us/articles/12836166036623-Product-Warranty-Period'),
  specs=dict(rearFacingLb=([5, 50], 'ex'), forwardFacingLb=([30, 65], 'ex'), reclinePositions=(10, 'ex'), warranty=('2 years, from purchase', 'war'))),
 # Nuna's US FAQ says 30 lb and 34 in. Caitlyn checked on Dec 30, 2026: it's 40 lb, so the manual's numbers stay.
 'nuna-revv': dict(productUrl=REVV_MAN, sources=dict(man=REVV_MAN),
  summary="A convertible that spins 360 degrees on its base, so you can buckle in facing the door. Rear-facing and forward-facing both stop at 40 lb and 43 in, with a 10-position recline.",
  specs=dict(rearFacingLb=([5, 40], 'man', "With the seat belt; 5 to 35 lb with the lower anchors. Nuna's US FAQ says 30 lb, so go by the label on your seat"),
   rearFacingMaxHeightIn=(43, 'man', "Nuna's US FAQ says 34 in, so go by the label on your seat"),
   forwardFacingLb=([30, 40], 'man'), forwardFacingMaxHeightIn=(43, 'man'), ageRange=('Birth up; forward-facing from at least 2 years old', 'man'),
   expirationYears=(10, 'man'), installMethods=('Vehicle belt or lower anchors, with the tether', 'man'), latch=(True, 'man'))),
 'nuna-revv-maxx': dict(summary="The REVV with more room to grow forward-facing: to 65 lb instead of 40, and 49 in instead of 43. Both rear-face to 40 lb, and it still spins 360 degrees in both directions."),
 'nuna-aace': dict(manualUrl=AACE_MAN, sources=dict(man=AACE_MAN), specs=dict(expirationYears=(10, 'man'), faaApproved=(False, 'man', NO_AIR))),
 'uppababy-mesa-v3': dict(manualUrl=MESA_MAN, sources=dict(man=MESA_MAN), specs=dict(expirationYears=(10, 'man', MADE))),
 'uppababy-aria-v2': dict(manualUrl=ARIA_MAN, sources=dict(man=ARIA_MAN),
  specs=dict(expirationYears=(10, 'man', "From the date of manufacture. UPPAbaby's manual from September 2025 says 7, so go by the label on your seat"),
   baseWeightLb=(12.8, 'ar', "UPPAbaby's travel system page says 12.6 lb"))),
 # Chicco took the NextFit pages down. The manual is still up, so the limits come from there.
 'chicco-nextfit': dict(productUrl='https://www.chiccousa.com/product-manuals/', manualUrl=NF_MAN, sources=dict(man=NF_MAN),
  specs=dict(rearFacingLb=([5, 40], 'man', 'With the seat belt; no LATCH over 35 lb'), rearFacingMaxHeightIn=(49, 'man'),
   forwardFacingLb=([22, 65], 'man'), forwardFacingMaxHeightIn=(49, 'man'), expirationYears=(8, 'man'))),
}
for _slug, _e in EXTRA.items():
    if _slug != 'nuna-revv-maxx': _e.setdefault('lastChecked', D)
