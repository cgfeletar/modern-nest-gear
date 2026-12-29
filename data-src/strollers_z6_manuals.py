"""Dec 29, 2026, last batch: makers' own numbers, plus the YOYO open sizes a store had listed with length and height swapped."""
CATEGORY = 'strollers'
MB = 'https://hellomockingbird.com/products/double-stroller-bassinet-bundle-black'
MM = 'https://air-original.imgix.net/760da96e-a763-4654-8f66-a14e76e8c159.pdf'
S2 = 'https://help.babyjogger.com/s/article/CITY-SELECT-2-CITY-SELECT-2-ECO-PRODCUT-SPECIFICATIONS'
S2K = 'https://newellbrands.imgix.net/2d1d6882-ca0d-3d16-8971-5d342f06021f/2d1d6882-ca0d-3d16-8971-5d342f06021f.pdf'
TV = 'https://nunababy.com/media/catalog/product/N/u/Nuna_TAVOnext_US_IM_000034F_65f0.pdf'
PR = 'https://www.cybex-online.com/en/us/p/st-pl-priam-5.html'
CM = 'https://www.chiccousa.com/on/demandware.static/-/Sites-Chicco-Library/default/dw299fd7db/manuals/strollers/Chicco-Corso-LE-Stroller-Product-Manual.pdf'
CP = 'https://www.chiccousa.com/shop-our-products/strollers/full-size/corso-le-modular-stroller/79557.html'
EXTRA = {
 'mockingbird-single-to-double-2': dict(productUrl=MB, manualUrl=MM, sources=dict(pg=MB), specs=dict(seatLimitLb=(50, 'pg', '45 lb in each seat as a double'), childHeightMaxIn=(42, 'pg'), basketLimitLb=(25, 'pg'),
  ageRange=('6 months to 50 lb (42 in); from birth with infant accessories', 'pg'), oneHandFold=(True, 'pg'), selfStanding=(True, 'pg'), reversibleSeat=(True, 'pg'))),
 'baby-jogger-city-select-2': dict(sources=dict(sp=S2, kit=S2K), specs=dict(unfoldedIn=([44.4, 23.8, 41.1], 'sp', "Length from Baby Jogger's spec sheet; width and height from its product page"),
  handlebarMinIn=(41.1, 'sp', 'Listed as 41.14 in'), handlebarMaxIn=(43.7, 'sp'), frontWheelIn=(7.5, 'sp'), rearWheelIn=(11.5, 'sp'), seatWidthIn=(11.4, 'sp', 'Listed as 11.42 in'), seatBackIn=(18.5, 'sp'),
  childHeightMaxIn=(40, 'kit', 'From the second seat kit instructions'))),
 'stokke-yoyo5': dict(sources=dict(st='https://strolleria.com/blogs/news/stokke-yoyo5-review-whats-new-how-it-compares'), specs=dict(unfoldedIn=([31.9, 17.7, 41.7], 'st'))),
 'stokke-yoyo3': dict(sources=dict(st='https://motherswork.com.sg/products/stokke-yoyo-3-frame'), specs=dict(unfoldedIn=([33.9, 17.3, 41.7], 'st', 'Listed as 106 H × 44 W × 86 L cm'))),
 'nuna-tavo-next': dict(manualUrl=TV, sources=dict(man=TV), specs=dict(seatLimitLb=(50, 'man'), childHeightMaxIn=(45, 'man'), basketLimitLb=(10, 'man'))),
 'cybex-priam': dict(sources=dict(pg=PR), specs=dict(basketLimitLb=(11, 'pg'))),
 'chicco-corso-le': dict(manualUrl=CM, sources=dict(man=CM, pg=CP), specs=dict(seatLimitLb=(50, 'pg'), basketLimitLb=(10, 'man'), oneHandFold=(True, 'pg'))),
}
