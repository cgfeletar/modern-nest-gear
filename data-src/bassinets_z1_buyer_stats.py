"""Buyer stats added Dec 28, 2026. Prices are the brand's regular price, never the sale price."""
CATEGORY = 'bassinets'
D = '2026-12-28'
HSHOP = 'https://www.halosleep.com/shop/bassinests'
HWAR = 'https://www.halosleep.com/pages/halo-1-year-warranty'
HSIG = 'https://www.halosleep.com/products/bassinest-4-0-signature'
HREG = "Register it with HALO when you buy it, or the coverage is void"
EXTRA = {
 'halo-bassinest-connected-swivel-sleeper-3-0': dict(
  sources=dict(z_pr='https://www.prweb.com/releases/halo-launches-the-bassinest-connected-swivel-sleeper-3-0--302397387.html', z_war=HWAR),
  specs=dict(priceUsd=(399.99, 'hc', '', D), releasedYear=(2025, 'z_pr', 'Announced March 11, 2025'), status=('Current', 'hc'),
   sideFolds=(True, '@swivels', 'The wall lowers'), bedHeightMaxIn=(30, '@swivels'), warranty=('1 year', 'z_war', HREG))),
 'halo-bassinest-swivel-sleeper-4-0-air': dict(
  sources=dict(z_pr='https://www.prweb.com/releases/halo-introduces-bassinest-4-0-air-a-breathable-evolution-of-its-iconic-bedside-sleeper-302729597.html', z_war=HWAR, z_sig=HSIG),
  specs=dict(priceUsd=(299.99, 'h4', '', D), releasedYear=(2026, 'z_pr', 'Announced March 31, 2026'), status=('Current', 'h4'),
   whatChanged=('The washable DreamWeave pad, and a redesigned base with a lower profile', 'z_pr', "HALO doesn't name the model it's comparing with"),
   sideFolds=(True, '@swivels', 'The wall lowers'), warranty=('1 year', 'z_war', HREG)),
  addOns=[('Extra fitted sheet (cotton)', 19.99, 'z_sig', D), ('Extra DreamWeave pad', 79.99, 'z_sig', D)]),
 'halo-2-in-1-bedside-sleeper': dict(
  sources=dict(z_shop=HSHOP, z_war=HWAR),
  specs=dict(priceUsd=(199.99, 'z_shop', '', D), status=('Current', 'z_shop'), warranty=('1 year', 'z_war', HREG))),
 'halo-bassinest-lite': dict(
  sources=dict(z_shop=HSHOP, z_war=HWAR),
  specs=dict(priceUsd=(149.99, 'z_shop', '', D), status=('Current', 'z_shop'), warranty=('1 year', 'z_war', HREG))),
 'snoo-smart-sleeper': dict(
  sources=dict(z_sn='https://happiestbaby.com/products/snoo-smart-sleeper'),
  specs=dict(priceUsd=(1995, 'z_sn', '', D), status=('Current', 'z_sn'), warranty=('1-year limited warranty', 'z_sn')),
  addOns=[('Extra fitted sheet', 24.95, 'z_sn', D), ('Extra SNOO Sleep Sack', 36.95, 'z_sn', D), ('SNOO Low Legs', 69.95, 'z_sn', D)]),
 'cradlewise-smart-crib': dict(
  sources=dict(z_cw='https://cradlewise.com/en-US/product/smart-crib'),
  specs=dict(priceUsd=(1999, 'z_cw', '', D), status=('Current', 'z_cw'))),
 'guava-lotus-bassinet-crib-bundle': dict(
  sources=dict(z_gl='https://www.guavafamily.com/collections/lotus'),
  specs=dict(priceUsd=(449.90, 'z_gl', 'Bassinet kit and crib together', D), status=('Current', 'z_gl')),
  addOns=[('Bassinet fitted sheet', 24.95, 'z_gl', D), ('Bassinet fitted sheet (organic cotton)', 41.95, 'z_gl', D), ('Crib fitted sheet (cotton)', 24.95, 'z_gl', D)]),
 'newton-bassinet-bedside-sleeper': dict(
  sources=dict(z_nc='https://www.newtonbaby.com/collections/bassinets'),
  specs=dict(priceUsd=(299.99, 'nb', '', D), status=('Current', 'nb'), sideFolds=(True, 'nb', 'One side has a zip-down opening'),
   dimsIn=([41.5, 22, 31.8], 'nb', '26.1 in tall at the lowest setting')),
  addOns=[('Extra sheets', 39.99, 'z_nc', D), ('Extra mattress cover', 49.99, 'z_nc', D)]),
 'newton-smart-bassinet': dict(
  sources=dict(z_nc='https://www.newtonbaby.com/collections/bassinets'),
  specs=dict(priceUsd=(499.99, 'z_nc', '', D), status=('Current', 'z_nc')),
  addOns=[('Extra sheets', 39.99, 'z_nc', D), ('Extra mattress cover', 49.99, 'z_nc', D)]),
 # Baby Delight's page only shows a price labeled "Sale price", so no price here.
 'baby-delight-beside-me-dreamer': dict(specs=dict(status=('Current', 'bd'),
   sideFolds=(True, 'bd', 'The side next to your bed unzips'), bedHeightMaxIn=(30, 'bd', 'And at least 22 in'),
   bedside=(True, 'bd', 'For adult beds 22 to 30 in tall'))),
 'baby-delight-beside-me-nova': dict(
  sources=dict(z_bn='https://www.babydelight.com/products/beside-me%E2%84%A2-nova-bassinet-with-stand?bvstate=pg%3A3%2Fct%3Ar'),
  specs=dict(status=('Current', 'z_bn'))),
 'maxi-cosi-iora': dict(specs=dict(priceUsd=(279.99, 'mi', '', D), status=('Current', 'mi'))),
 'maxi-cosi-starling': dict(specs=dict(priceUsd=(949.99, 'ms', '', D), status=('Current', 'ms'))),
 'graco-dreammore-bedside-bassinet': dict(
  sources=dict(z_g='https://gracobaby.com/home-and-gear/bassinets'), specs=dict(priceUsd=(139.99, 'z_g', '', D))),
 'graco-smartsense-soothing-bassinet': dict(
  sources=dict(z_g='https://gracobaby.com/home-and-gear/bassinets'), specs=dict(priceUsd=(399.99, 'z_g', '', D))),
 'stokke-snoozi': dict(specs=dict(priceUsd=(479, 'sz', '', D), status=('Current', 'sz'))),
 'ingenuity-dream-grow-bedside-bassinet': dict(
  sources=dict(z_k='https://shop.kids2.com/products/ingenuity-dream-and-grow-bedside-bassinet'),
  specs=dict(priceUsd=(149.99, 'z_k', '', D), useLimit=('Baby reaches 12 months or 25 lb, whichever comes first', 'z_k'))),
 'dream-on-me-karley-bassinet': dict(
  sources=dict(z_dk='https://dreamonme.com/karley-bassinet'), specs=dict(priceUsd=(59.99, 'z_dk', '', D), status=('Current', 'z_dk'))),
 'chicco-close-to-you-3-in-1': dict(specs=dict(priceUsd=(349.99, 'cc', '', D), status=('Current', 'cc'),
   sideFolds=(True, 'cc', 'The sides lower to turn it into a changing table'))),
 'bugaboo-stardust': dict(specs=dict(priceUsd=(349, 'bs', '', D), status=('Current', 'bs'))),
 'babybjorn-cradle': dict(
  sources=dict(z_bb='https://www.babybjorn.com/products/baby-cradle-and-travel-crib/baby-cradle/'),
  specs=dict(priceUsd=(299.99, 'z_bb', 'White', D), status=('Current', 'z_bb')),
  addOns=[('Fitted sheet (organic cotton)', 29.99, 'z_bb', D), ('Canopy', 74.99, 'z_bb', D)]),
 'nuna-mixx-bassinet-stand': dict(
  sources=dict(z_nu='https://nunababy.com/usa/all-products'), specs=dict(status=('Current', 'z_nu'))),
}
