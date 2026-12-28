"""Buyer stats added Dec 28, 2026: price, version history, what's in the box, basket size, what the weight counts.
'@key' = same source as that spec. Prices need a date (rule J)."""
CATEGORY = 'strollers'
D = '2026-12-28'
UB_PRICE = 'https://uppababy.com/blog/our-same-premium-baby-gear-now-at-lower-prices'
MB = 'https://www.macrobaby.com/blogs/newborn-baby-blogs/uppababy-vista-v3-stroller-guide'
STR = 'https://strolleria.com/collections/uppababy-vista-v3-stroller-and-accessories'
LARK = 'https://www.thehappylark.com/collections/uppababy'
BUG_NEW = 'https://www.bugaboo.com/us-en/new-arrivals/'
THULE_PR = 'https://www.thule.com/de-ch/press-room/press-room-thule-urban-glide3'
def box(**k):  # yes/no answers read straight off the "in the box" list
    return {n: (v, '@includes') if not isinstance(v, tuple) else (v[0], '@includes', v[1]) for n, v in k.items()}
def w(text): return dict(weightIncludes=(text, '@weightLb'))

EXTRA = {
 'uppababy-vista-v3': dict(
  sources=dict(z_price=UB_PRICE, z_mb=MB, z_str=STR, z_lark=LARK),
  specs=dict(priceUsd=(999.99, 'z_price', 'Same price at Strolleria that day', D),
   releasedYear=(2024, 'z_mb', 'Late 2024'), lineSinceYear=(2006, 'z_mb'), replaces=('Vista V2 (2020)', 'z_mb'),
   whatChanged=('All-season seat with a removable liner and mesh back, magnetic harness buckle, new suspension and wheels, second seat now takes 40 lb instead of 35', 'z_mb'),
   status=('Current', 'z_mb'), cupHolder=(False, 'z_lark', 'Sold separately'), **box(rainCover=(True, 'Rain shield')), **w('Frame and seat')),
  addOns=[
   ('Bassinet V3', 279.99, 'z_lark', D, 'To use it from birth, unless you have an infant car seat that fits'),
   ('RumbleSeat V3 (second seat)', 299.99, 'z_str', D, 'To seat a second child'),
   ('Upper adapters', 39.99, 'z_str', D, 'For some two-kid setups'),
   ('Lower adapters', 39.99, 'z_lark', D, 'For some two-kid setups'),
   ('Snack tray', 59.99, 'z_lark', D),
   ('Cup holder', 39.99, 'z_albee', D)]),
 'uppababy-cruz-v3': dict(
  sources=dict(z_pr='https://www.prnewswire.com/news-releases/uppababys-new-cruz-v3-just-dropped-and-its-kind-of-a-big-deal-302518794.html'),
  specs=dict(releasedYear=(2025, 'z_pr', 'Announced August 5, 2025'), replaces=('Cruz V2', 'z_pr'),
   whatChanged=('Lay-flat seat usable from birth, one-hand leg rest and recline, footrest and bumper bar tuck in as it folds, new suspension', 'z_pr'),
   bumperBar=(True, '@foldType'), **box(rainCover=(True, 'Rain shield')), **w('Frame and seat'))),
 'uppababy-minu-v3': dict(
  sources=dict(z_pr='https://prnewswire.com/news-releases/uppababy-debuts-minu-v3-minu-duo--updates-to-warranty-and-travelsafe-programs-302349486.html'),
  specs=dict(releasedYear=(2025, 'z_pr', 'On sale from March 2025'))),
 'bugaboo-donkey-6': dict(
  sources=dict(z_us='https://www.bugaboo.com/us-en/strollers/bugaboo-donkey-6-single/bugaboo-donkey-6-2-in-1-stroller-PM007807.html',
   z_nt='https://nurserytoday.co.uk/2026/03/03/bugaboo-launches-donkey-6/', z_ret='https://www.bugaboo.com/be-en/bundles/donkey-5/'),
  specs=dict(priceUsd=(1699, 'z_us', 'Single, with seat and bassinet', D), releasedYear=(2026, 'z_nt', 'March 2026'),
   replaces=('Donkey 5', 'z_ret'), status=('Current', 'z_us'),
   unfoldedIn=([34.2, 23.6, 43.7], 'z_us', 'Single mode with the seat. Bugaboo says double mode is 5.5 in wider'),
   foldedIn=([35.4, 24.2, 22], 'z_us', 'One piece, with the seat'), basketSize=('70 L', 'z_us'),
   **box(bumperBar=True), **w('With the seat'))),
 'bugaboo-kangaroo': dict(
  sources=dict(z_us='https://www.bugaboo.com/us-en/strollers/bugaboo-kangaroo/bugaboo-kangaroo-stroller-PM008140.html', z_ir='https://www.bugaboo.com/nl-en/impactreport2024/'),
  specs=dict(priceUsd=(1099, 'z_us', 'One seat', '2026-10-27'), releasedYear=(2024, 'z_ir'), status=('Current', 'z_us'), basketSize=('70 L', 'z_us'), basketLimitLb=(28.6, 'z_us'))),
 'bugaboo-fox-5': dict(
  sources=dict(z_pr='https://www.prnewswire.com/news-releases/bugaboo-updates-iconic-stroller-with-launch-of-fox-5-301772604.html',
   z_ren='https://www.bugaboo.com/us-en/strollers/bugaboo-fox-5-renew/bugaboo-fox-5-renew-2-in-1-stroller-PM007634.html'),
  specs=dict(releasedYear=(2023, 'z_pr', 'March 2023'), status=('Newer version out', 'z_ren', 'The Fox 5 Renew: new bassinet design and mattress, more recycled materials'),
   **box(cupHolder=True), **w('With the seat'))),
 'bugaboo-dragonfly': dict(sources=dict(z_new=BUG_NEW),
  specs=dict(status=('Newer version out', 'z_new', 'The Dragonfly Plus'), **box(bumperBar=True), **w('With the seat'))),
 'bugaboo-butterfly-2': dict(sources=dict(z_new=BUG_NEW),
  specs=dict(status=('Newer version out', 'z_new', 'The Butterfly 2 Plus'), **box(bumperBar=True))),
 'nuna-demi-next': dict(sources=dict(z_bl='https://www.blossom.baby/tag/nuna'),
  specs=dict(releasedYear=(2023, 'z_bl', 'October 20, 2023'), replaces=('DEMI grow', 'z_bl'),
   whatChanged=('Bigger basket and front wheels, calf support and footrest, more upright seat positions, rider board included', 'z_bl'),
   **box(rainCover=True), **w('Not the insert, canopy or arm bar'))),
 'nuna-triv-next': dict(sources=dict(z_bl='https://www.blossom.baby/tag/nuna', z_mn='https://www.modernnursery.com/blogs/all/nuna-triv-vs-mixx-vs-swiv-vs-demi-icon'),
  specs=dict(priceUsd=(800, 'z_mn', "Store's regular price", '2026-09-05'), releasedYear=(2022, 'z_bl', 'Late 2022'), status=('Current', 'z_mn'), **w('Not the insert, canopy or arm bar')),
  addOns=[('SWIV & TRIV bassinet with stand', 500, 'z_mn', '2026-09-05', 'To use it from birth, unless you have a Nuna PIPA car seat')]),
 'nuna-mixx-next': dict(specs=dict(**box(bumperBar=(True, 'Nuna calls it an arm bar')), **w('Not the arm bar or insert'))),
 'nuna-tavo-next': dict(specs=dict(**box(bumperBar=(True, 'Nuna calls it an arm bar')), **w('Not the insert, canopy or arm bar'))),
 'nuna-trvl': dict(specs=w('Not the canopy or arm bar')),
 'thule-urban-glide-3': dict(sources=dict(z_pr=THULE_PR, z_us='https://www.thule.com/en-us/strollers/jogging-strollers/thule-urban-glide-3-_-10101986'),
  specs=dict(priceUsd=(799.95, 'z_us', '', '2026-09-07'), releasedYear=(2024, 'z_pr', 'February 1, 2024'), status=('Current', 'z_us'),
   whatChanged=('Built-in leg rest, longer canopy', 'z_ie')),),
 'thule-urban-glide-3-double': dict(sources=dict(z_pr=THULE_PR, z_us='https://www.thule.com/en-us/strollers/full-size-strollers/thule-urban-glide-3-double-baby-bundle-_-10101998b0',
   z_nord='https://www.nordstrom.com/s/urban-glide-3-double-all-terrain-stroller/8599139', z_pbk='https://www.potterybarnkids.com/products/thule-urban-glide-3-double-stroller/'),
  specs=dict(priceUsd=(999.95, 'z_us', '', D), releasedYear=(2024, 'z_pr', 'February 1, 2024'), status=('Current', 'z_us'),
   unfoldedIn=([48.8, 31.1, 44.5], 'z_nord')),
  conflicts=[('unfoldedIn', [41, 31.5, 45.75], 'z_pbk')]),
 'bumbleride-indie-twin': dict(sources=dict(z_br='https://bumbleride.com/products/indie-twin-double-stroller', z_str='https://strolleria.com/products/bumbleride-indie-twin-double-jogging-stroller', z_kl='https://www.kidslandusa.com/products/bumbleride-indie-twin-jogging-stroller'),
  specs=dict(priceUsd=(1099, 'z_br', '', D), status=('Current', 'z_br'), basketSize=('17 × 23 × 11 in', 'z_br'), foldedIn=([33.5, 29.5, 14.5], 'z_br'),
   unfoldedIn=([36, 29.5, 40], 'z_str'), rainCover=(False, 'z_br', 'Sold separately')),
  conflicts=[('unfoldedIn', [46, 30, 40], 'z_kl')],
  addOns=[('Rain cover', 89, 'z_br', D)]),
 'zoe-twin-v3': dict(sources=dict(z_zoe='https://zoebaby.com/products/zoe-twin-double-stroller'),
  specs=dict(priceUsd=(599, 'z_zoe', '', D), status=('Current', 'z_zoe'), basketSize=('22 W × 7 D × 18 L in', 'z_zoe'), rainCover=(False, 'z_zoe', 'Sold separately'),
   **box(cupHolder=(True, 'Two for the kids; the parent one is extra'), bumperBar=(True, 'Zoe calls it a belly bar'))),
  addOns=[('Car seat adapter (UPPAbaby, Nuna, or Graco and Chicco)', 55, 'z_zoe', D, 'To click in an infant car seat'), ('Parent cup holder', 10, 'z_zoe', D)]),
 'chicco-corso-le': dict(specs=dict(**box(cupHolder=(True, 'For the parent')), **w('Toddler setup'))),
 'cybex-gazelle-s': dict(specs=dict(**box(cupHolder=True, rainCover=True, bumperBar=True), foldsWithBothSeats=(True, '@foldType'))),
 'cybex-priam': dict(specs=box(cupHolder=True, rainCover=True, bumperBar=True)),
 'evenflo-pivot-xpand': dict(specs=box(cupHolder=(True, 'For the parent'))),
 'joovy-zoom-360-ultralight': dict(specs=box(cupHolder=(True, 'In the parent organizer'))),
 'mockingbird-single-to-double-2': dict(specs=dict(**box(bumperBar=True), **w('One seat'))),
 'graco-ready2grow-2': dict(specs=dict(foldsWithBothSeats=(True, '@foldType'))),
 'stokke-yoyo3': dict(specs=w('The 6+ setup')),
 'thule-shine': dict(specs=box(bumperBar=True, rainCover=True)),
}
EXTRA['uppababy-vista-v3']['sources']['z_albee'] = 'https://www.albeebaby.com/products/uppababy-vista-v3-twin-stroller-with-rumbleseat-v3-bassinet-bundle-savannah'
EXTRA['thule-urban-glide-3']['sources']['z_ie'] = 'https://www.thule.com/en-ie/press-room/press-room-thule-urban-glide3'
