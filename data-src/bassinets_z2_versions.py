"""Second-latest versions of popular bassinets, added Dec 28, 2026."""
CATEGORY = 'bassinets'
D = '2026-12-28'
PRODUCTS = {
 'halo-bassinest-swivel-sleeper-3-0': dict(
  name='HALO BassiNest Swivel Sleeper 3.0', brand='HALO', model='BassiNest Swivel Sleeper 3.0', subtype='Standalone',
  summary="The BassiNest before the 4.0: same 360° swivel and lowering wall, on a slightly wider base. HALO still sells it, and it lists for less than the 4.0 Air.",
  productUrl='https://www.halosleep.com/products/bassinest-swivel-sleeper-3-0-4792',
  retailers=[{'name': 'Target', 'url': 'https://www.target.com/p/halo-innovations-bassinest-swivel-sleeper-3-0-gray/-/A-83703603'}],
  sources=dict(h3='https://www.halosleep.com/products/bassinest-swivel-sleeper-3-0-4792', shop='https://www.halosleep.com/shop/bassinests',
   t3='https://www.target.com/p/halo-innovations-bassinest-swivel-sleeper-3-0-gray/-/A-83703603',
   war='https://www.halosleep.com/pages/halo-1-year-warranty', sig='https://www.halosleep.com/products/bassinest-4-0-signature'),
  specs=dict(priceUsd=(249.99, 'h3', '', D), status=('Newer version out', 'shop', 'HALO sells it next to the 4.0'),
   weightLimitLb=(20, 'h3'), useLimit=('Baby pushes up on hands and knees, or reaches 20 lb', 'h3'),
   ageRange=('Up to 5 months or 20 lb, whichever is sooner', 'h3'),
   footprintIn=([34, 34], 'h3', 'Base. Overall height is 36 to 42.5 in'),
   mattressIn=([30, 18], 't3', "HALO's answer on Target; the listing gives the interior as 30 × 17 in"),
   weightLb=(22.6, 'h3', 'The bassinet part alone is 9 lb'), bedHeightMaxIn=(30, 'h3', 'HALO lists beds 23.5 to 30 in tall'),
   swivels=(True, 'h3', '360°, with a lowering wall'), sideFolds=(True, 'h3', 'The wall lowers'), meshSides=(True, 'h3'),
   mattressIncluded=(True, 'h3'), materials=('Mesh walls and sleep area 100% polyester; pad: polyester cover, polyurethane foam core', 'h3'),
   warranty=('1 year', 'war', 'Register it with HALO when you buy it, or the coverage is void'), includes=('Pad, fitted sheet', 'h3')),
  addOns=[('Extra fitted sheet (cotton)', 19.99, 'sig', D), ('Replacement pad', 32.99, 'sig', D), ('DreamWeave pad', 79.99, 'sig', D)]),
 'uppababy-remi': dict(
  name='UPPAbaby Remi Playard', brand='UPPAbaby', model='Remi Playard', subtype='Travel',
  summary="The first Remi: a 20 lb playard with a zip-on bassinet that packs into a storage bag. The changing station was an extra; the V2 includes it.",
  productUrl='https://uppababy.com/at-home/playard/remi/',
  retailers=[{'name': 'Pottery Barn Kids', 'url': 'https://www.potterybarnkids.com/products/uppababy-remi-playard/'}],
  sources=dict(r1='https://uppababy.com/at-home/playard/remi/', bl='https://www.babylist.com/gp/uppababy-remi-travel-crib-playard/24435/1052638'),
  specs=dict(priceUsd=(299.99, 'bl', 'From Babylist, which no longer sells it', '2026-12-24'),
   status=('Newer version out', 'r1', 'The Remi V2'),
   weightLimitLb=(20, 'r1', 'Bassinet; playard to 35 in tall'), useLimit=('Bassinet: baby can push up on hands and knees or roll over, or reaches 20 lb', 'bl'),
   dimsIn=([40.5, 26, 28.5], 'r1'), weightLb=(20, 'r1', 'Playard and mattress'), meshSides=(True, 'bl'),
   foldsForTravel=(True, 'r1', 'Folds to 11 × 10 × 28.5 in'), mattressIncluded=(True, 'r1'),
   materials=('Triple-layer air mesh mattress; organic cotton mattress cover', 'r1'), warranty=('3 years', 'r1'),
   includes=('Playard, zip-on bassinet, mattress, organic cotton mattress cover, storage bag', 'r1'))),
}
for _v in PRODUCTS.values():
    _v['recallChecked'] = D
    _v['lastChecked'] = D
EXTRA = {
 'halo-bassinest-swivel-sleeper-4-0-air': dict(previousVersion='halo-bassinest-swivel-sleeper-3-0'),
 'uppababy-remi-v2': dict(previousVersion='uppababy-remi',
  sources=dict(z_st='https://strolleria.com/products/uppababy-remi-v2-playard', z_r1='https://uppababy.com/at-home/playard/remi/'),
  specs=dict(priceUsd=(299.99, 'z_st', "Store's price; UPPAbaby's page doesn't show one", D), status=('Current', 'ur'), replaces=('Remi', 'z_r1'),
   whatChanged=('The changing station is included; on the first Remi it was a separate accessory', 'z_r1', "What comes with the V2 is on UPPAbaby's V2 page"))),
}
