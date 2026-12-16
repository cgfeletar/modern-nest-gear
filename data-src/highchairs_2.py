CATEGORY = 'high-chairs'
PRODUCTS = {
 'graco-blossom-6-in-1': dict(
  name='Graco Blossom 6-in-1 High Chair', brand='Graco', model='Blossom 6-in-1 Convertible High Chair (1925913)', subtype='Convertible',
  summary="Six heights, three recline positions and wheels, rated to 40 lb as a high chair and 60 lb as a toddler booster. It can also seat two kids at once.",
  productUrl='https://www.gracobaby.com/shop/home-and-gear/high-chairs/blossom-6-in-1-convertible-high-chair/SAP_1925913.html',
  retailers=[{'name':'Target','url':'https://www.target.com/p/graco-blossom-6-in-1-seating-system-convertible-high-chair-studio/-/A-50803428'},{'name':'Walmart','url':'https://www.walmart.com/ip/51723068'}],
  sources=dict(gb='https://www.gracobaby.com/shop/home-and-gear/high-chairs/blossom-6-in-1-convertible-high-chair/SAP_1925913.html'),
  specs=dict(footprintIn=([22.5,29,41],'gb'), weightLb=(32.56,'gb'), weightLimitLb=(40,'gb'),
   chairLimitLb=(60,'gb','As a toddler booster'), ageRange=('Up to 6 years','gb'), heightPositions=(6,'gb'),
   recline=(True,'gb','3 recline positions'), harnessPoints=(5,'gb','Converts between 3- and 5-point'),
   wheels=(True,'gb','Front wheels and locking rear casters'), trayIncluded=(True,'gb'),
   trayDishwasher=(True,'gb','The removable tray insert'), convertsToToddler=(True,'gb'),
   convertsTo=('Infant booster, toddler booster and youth chair; can seat two kids at once','gb'))),
 'chicco-polly': dict(
  name='Chicco Polly High Chair', brand='Chicco', model='Polly High Chair (79756)', subtype='Compact',
  summary="Seven heights, three recline positions and wheels, then a fold that stands on its own about 11 in wide. Rated for 6 to 36 months, up to 40 lb.",
  productUrl='https://www.chiccousa.com/shop-our-products/high-chairs-and-boosters/standard-high-chairs/polly-high-chair/79756.html',
  retailers=[{'name':'Target','url':'https://www.target.com/p/chicco-polly-compact-fold-easy-clean-highchair/-/A-82445524'},{'name':"Kohl's",'url':'https://www.kohls.com/product/prd-6651431/chicco-polly-adjustable-high-chair.jsp'}],
  sources=dict(cp='https://www.chiccousa.com/shop-our-products/high-chairs-and-boosters/standard-high-chairs/polly-high-chair/79756.html'),
  specs=dict(weightLb=(23.2,'cp'), weightLimitLb=(40,'cp'), ageRange=('6 to 36 months, up to 40 lb','cp'),
   heightPositions=(7,'cp'), recline=(True,'cp','3 recline positions'), harnessPoints=(5,'cp'),
   wheels=(True,'cp'), folds=(True,'cp','Stands on its own, about 11 in wide folded'), trayIncluded=(True,'cp')),
  recall='resolved', recallUrl='https://www.cpsc.gov/Recalls/2012/Chicco-Polly-High-Chairs-Recalled-Due-to-Laceration-Hazard',
  recallNote='A 2012 recall covered older Polly chairs with model numbers such as 00063803430070 on a label under the seat, for a laceration hazard. The Polly listed here is item 79756.'),
 'skip-hop-eon': dict(
  name='Skip Hop EON 4-in-1 High Chair', brand='Skip Hop', model='EON 4-in-1 High Chair', subtype='Convertible',
  summary="High chair, two kinds of booster and a big-kid chair rated to 80 lb. The tray insert goes in the dishwasher, and the legs are FSC-certified wood.",
  productUrl='https://www.carters.com/p/eon-4-in-1-high-chair-grey-white/V_9M494410',
  retailers=[{'name':'Target','url':'https://www.target.com/p/skip-hop-eon-4-in-1-high-chair-gray-white/-/A-83641066'},{'name':'Babylist','url':'https://www.babylist.com/gp/skip-hop-eon-4-in-1-multi-stage-high-chair/23305/1965931'}],
  sources=dict(sh='https://api.carters.com/skiphop-infant-feeding/194135799806.html',
   mb='https://www.macrobaby.com/collections/new-collection/products/skip-hop-eon-4-in-1-high-chair-grey-white'),
  specs=dict(footprintIn=([26.4,27.4,36],'sh','Listed as 26.4L × 27.4D × 36H, as a high chair'), weightLb=(13,'mb'),
   weightLimitLb=(33,'sh','High chair mode, 6 months to 3 years'), chairLimitLb=(80,'sh','As the big kid chair, up to 5 years'),
   ageRange=('High chair 6 months to 3 years; big kid chair up to 5 years','sh'), harnessPoints=(5,'sh','Removable'),
   trayIncluded=(True,'sh'), trayDishwasher=(True,'sh','The tray insert'), convertsToToddler=(True,'sh'),
   convertsTo=('Dining booster, tableside booster and big kid chair','sh'), material=('FSC-certified wood legs; wipe-clean plastic seat','sh'))),
 'ingenuity-smartclean-trio-elite': dict(
  name='Ingenuity SmartClean Trio Elite', brand='Ingenuity', model='SmartClean Trio Elite 3-in-1 High Chair, Slate (11610)', subtype='Convertible',
  summary="A high chair on wheels that turns into a chair-top booster and a toddler seat, and can seat two kids at once. From 6 months, up to 50 lb.",
  productUrl='https://shop.kids2.com/products/ingenuity-smartclean-trio-elite-3in1-high-chair-slate',
  retailers=[{'name':'Walmart','url':'https://www.walmart.com/ip/864553381'},{'name':"Kohl's",'url':'https://www.kohls.com/product/prd-7087453/ingenuity-smartclean-trio-elite-3-in-1-high-chair-slate.jsp'}],
  sources=dict(ig='https://shop.kids2.com/products/ingenuity-smartclean-trio-elite-3in1-high-chair-slate'),
  specs=dict(footprintIn=([35.04,22.44,43.31],'ig','Listed as 43.31 in (H) × 35.04 in (W) × 22.44 in (L)'),
   weightLimitLb=(50,'ig','Listed as the maximum weight for use'), ageRange=('From 6 months','ig'),
   wheels=(True,'ig'), trayIncluded=(True,'ig'), convertsToToddler=(True,'ig'),
   convertsTo=('Chair-top booster and toddler seat; can seat two kids at once','ig'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-15')
    _v.setdefault('lastChecked', '2026-12-15')
