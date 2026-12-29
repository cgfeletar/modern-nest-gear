"""Buyer stats added Dec 28, 2026, read from pages we already cite. '@key' = same source as that spec."""
CATEGORY = 'car-seats'
EXTRA = {}
def put(slug, **k): EXTRA.setdefault(slug, dict(specs={}))['specs'].update(k)
for s in ('britax-galaxy360-slim britax-highpoint britax-one4life-clicktight britax-poplar chicco-kidfit-cleartex-plus chicco-onefit-cleartex clek-fllo clek-foonf clek-liing '
          'clek-ozzi cybex-cloud-t maxi-cosi-emme-360 maxi-cosi-peri-180 nuna-aace nuna-exec-next nuna-pipa-rx uppababy-aria-v2 uppababy-mesa-v3').split():
    put(s, noAddedFr=(True, '@materials'))
for s in ('britax-galaxy360-slim britax-highpoint britax-poplar chicco-gofit-plus chicco-onefit-cleartex clek-liing cosco-scenera-extend cybex-cloud-t cybex-solution-g2 '
          'evenflo-gotime-lx maxi-cosi-emme-360 nuna-exec-next').split():
    put(s, coverWashable=(True, '@materials'))
for s in 'cosco-scenera-extend maxi-cosi-emme-360 maxi-cosi-peri-180 uppababy-aria-v2 uppababy-mesa-v3'.split():
    put(s, fmvss213a=(True, '@sideImpact'))
for s in 'chicco-keyfit-35 cybex-aton-g2 cybex-cloud-t doona-plus maxi-cosi-peri-180 nuna-pipa-rx nuna-pipa-urbn'.split():
    put(s, installNoBase=(True, '@installMethods'))
for s in 'clek-liing uppababy-aria-v2 uppababy-mesa-v3'.split():
    put(s, installNoBase=(True, '@installMethods', 'With a European belt path'))

# Researched Dec 28, 2026: prices, versions and blanks from brand pages, then stores.
D = '2026-12-28'
def more(slug, sources, **k):
    put(slug, **k); EXTRA[slug].setdefault('sources', {}).update(sources)
NL = dict(z_nl='https://nunababy.com/usa/car-seats')
CY = dict(z_cy='https://cybex-online.com/en-us/car-seats')
UC = 'https://uppababy.com/car-seat-comparison/'
DV = 'https://www.doona.com/en-us/parenting-tips/comparing-doona-and-doona-x-product-features'
more('uppababy-mesa-v3', dict(z_uc=UC, z_alb='https://www.albeebaby.com/blogs/from-the-cradle/uppababy-mesa-v2-vs-the-mesa-v3-whats-new', z_st='https://strolleria.com/pages/all-new-updated-uppababy-mesa-v3'),
  priceUsd=(349.99, 'z_alb', "Albee Baby's regular price; same at Babylist that day", D), releasedYear=(2025, 'z_st'), status=('Current', 'z_uc'), replaces=('Mesa V2', 'z_alb'),
  whatChanged=('UPF 50+ canopy instead of UPF 25+, peek-a-boo window, magnetic buckle holders', 'z_alb'), loadLeg=(False, 'z_uc'))
more('uppababy-aria-v2', dict(z_uc=UC, z_st='https://strolleria.com/blogs/news/all-new-uppababy-aria-v2-car-seat-spotlight', z_mb='https://www.macrobaby.com/blogs/newborn-baby-blogs/uppababy-aria-vs-aria-v2-what-s-the-difference-and-which-one-is-right-for-you'),
  releasedYear=(2025, 'z_mb'), lineSinceYear=(2024, 'z_mb'), status=('Current', 'z_uc'), replaces=('Aria (2024)', 'z_st'),
  whatChanged=('Slightly longer seat, new ventilation panels, redesigned base', 'z_st'),
  expirationYears=(7, 'z_st', 'From the date of manufacture'), reclinePositions=(4, 'z_st', 'On the base'), harnessPositions=(25, 'z_uc', 'Headrest positions'))
more('nuna-rava', dict(z_vs='https://www.modernnursery.com/blogs/all/nuna-rava-vs-rava-next'), status=('Newer version out', 'z_vs', 'The RAVA next, January 2026'),
  expirationYears=(10, 'z_vs', 'From the date of manufacture'), faaApproved=(True, 'z_vs'), noAddedFr=(True, 'z_vs'))
more('nuna-revv', dict(z_alb='https://www.albeebaby.com/blogs/from-the-cradle/nuna-revv-maxx'), status=('Newer version out', 'z_alb', 'The REVV maxx'))
more('nuna-exec-next', {**NL, 'z_x': 'https://nunababy.com/usa/exec-next-all-in-one-car-seat'}, priceUsd=(720, 'z_nl', None, D), status=('Current', 'z_nl'),
  fmvss213a=(True, 'z_x'), harnessPositions=(12, 'z_x', 'Headrest positions'))
for s in 'nuna-pipa-rx nuna-aace'.split(): more(s, NL, status=('Current', 'z_nl'))
more('nuna-pipa-urbn', NL, status=('Current', 'z_nl', 'Sold in travel systems'))
more('cybex-cloud-t', CY, priceUsd=(649.95, 'z_cy', 'Starting price, with the load leg base', D), status=('Current', 'z_cy'))
more('cybex-aton-g2', CY, priceUsd=(399.95, 'z_cy', 'With the load leg base', D), status=('Current', 'z_cy'))
more('cybex-solution-g2', CY, priceUsd=(299.95, 'z_cy', None, D), status=('Current', 'z_cy'))
more('doona-plus', dict(z_vs=DV, z_dl='https://www.dillards.com/p/doona-infant-convertible-car-seat-and-stroller/508697834?googleShop=Y'),
  status=('Newer version out', 'z_vs', 'The Doona X. Doona still sells both'), noRethread=(False, 'z_vs'), coverWashable=(True, 'z_dl'),
  expirationYears=(6, 'z_dl', "From the date of purchase, on Dillard's listing"))
CK = 'Clek says the seat cushion comes off'
more('clek-foonf', dict(z_f='https://clekinc.com/products/foonf'), priceUsd=(699.99, 'z_f', None, D), status=('Current', 'z_f'), harnessPositions=(6, 'z_f'),
  rearFacingSpaceIn=(33, 'z_f', "Clek's fore-aft measurement"), coverWashable=(True, 'z_f', 'Listed for the Ziip covers'), coverOffInstalled=(True, 'z_f', CK))
more('clek-fllo', dict(z_f='https://clekinc.com/products/fllo'), priceUsd=(499.99, 'z_f', None, D), status=('Current', 'z_f'), harnessPositions=(6, 'z_f'),
  rearFacingSpaceIn=(32.5, 'z_f', "Clek's fore-aft measurement; 29 in without the anti-rebound bar"), coverWashable=(True, 'z_f', 'Listed for the Ziip covers'), coverOffInstalled=(True, 'z_f', CK))
more('graco-4ever-dlx', dict(z_g='https://www.gracobaby.com/shop/car-seats/toddler-car-seats/all-in-one-car-seats/4ever-dlx-4-in-1-car-seat/SAP_2215505.html'),
  priceUsd=(319.99, 'z_g', None, D), rotating=(False, 'z_g'), noRethread=(True, 'z_g'), coverWashable=(True, 'z_g'), coverOffInstalled=(True, 'z_g'))
more('maxi-cosi-peri-180', dict(z_p='https://maxicosi.com/products/peri-180-rotating-infant-car-seat-ic364'), priceUsd=(499.99, 'z_p', None, D), status=('Current', 'z_p'), coverWashable=(True, 'z_p'))
more('chicco-keyfit-30', dict(z_c='https://www.chiccousa.com/shop-our-products/car-seats/infant/keyfit-30-cleartex-infant-car-seat/87002.html'),
  installNoBase=(True, 'z_c', 'Chicco has a video on it for the KeyFit and KeyFit 30'))
more('britax-poplar', dict(z_t='https://www.target.com/p/britax-poplar-convertible-car-seat-slim-17-34-design-clicktight-technology-stone-onyx/-/A-94586798'),
  forwardFacingLb=([30, 65], 'z_t'), forwardFacingMaxHeightIn=(49, 'z_t', 'From 35 in'), latch=(True, 'z_t'))
