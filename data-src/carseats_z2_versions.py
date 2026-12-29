"""Newer and older versions added Dec 28, 2026, so popular seats can be compared side by side."""
CATEGORY = 'car-seats'
D = '2026-12-28'
MESA2 = 'https://uppababy.com/car-seats/infant/mesa-v2/'
ALB_MESA = 'https://www.albeebaby.com/blogs/from-the-cradle/uppababy-mesa-v2-vs-the-mesa-v3-whats-new'
STR_MESA = 'https://strolleria.com/pages/all-new-updated-uppababy-mesa-v3'
STR_ARIA = 'https://strolleria.com/blogs/news/all-new-uppababy-aria-v2-car-seat-spotlight'
BL_ARIA = 'https://babylist.com/gp/uppababy-aria-lightweight-infant-car-seat/46330/1879482'
RN = 'https://nunababy.com/usa/rava-next-convertible-car-seat'
RM = 'https://nunababy.com/usa/revv-maxx-convertible-car-seat'
MN_RN = 'https://www.modernnursery.com/products/nuna-rava-next-convertible-car-seat'
MN_VS = 'https://www.modernnursery.com/blogs/all/nuna-rava-vs-rava-next'
ALB_RM = 'https://www.albeebaby.com/blogs/from-the-cradle/nuna-revv-maxx'
DX = 'https://www.doona.com/en-us/car-seat-stroller/collections/doona-x-dusty-sage'
DX_VS = 'https://www.doona.com/en-us/parenting-tips/comparing-doona-and-doona-x-product-features'
BL_DX = 'https://www.babylist.com/gp/doona-doona-x-infant-car-seat-stroller/84621/3404300'

PRODUCTS = {
 'uppababy-mesa-v2': dict(
  name='UPPAbaby Mesa V2', brand='UPPAbaby', model='Mesa V2', subtype='Infant',
  summary="The Mesa before the V3. Same carrier size, same 9 lb base and same limits: 4 to 30 lb and up to 32 in. No load leg on the base.",
  productUrl=MESA2,
  retailers=[{'name':'Pottery Barn Kids','url':'https://www.potterybarnkids.com/products/uppababy-mesa-v2-infant-car-seat/'},{'name':'Babylist','url':'https://babylist.com/gp/uppababy-mesa-v2/24450/1052656'}],
  sources=dict(m2=MESA2, alb=ALB_MESA, st=STR_MESA),
  specs=dict(widthIn=(17,'m2'), dimsIn=([25.8,17,23],'m2','Carrier; 28 × 17 × 25 in on the base'),
   carrierWeightLb=(9.9,'alb','UPPAbaby says "under 10 lbs"'), baseWeightLb=(9,'m2'),
   rearFacingLb=([4,30],'m2'), rearFacingMaxHeightIn=(32,'m2'), ageRange=('From birth, about 0 to 1 year','m2'),
   installMethods=('Base with auto-retracting LATCH; carrier alone with European belt routing','m2'), latch=(True,'m2'),
   loadLeg=(False,'st'), antiRebound=(True,'m2','Carry handle has an anti-rebound position'), baseIncluded=(True,'m2'),
   installNoBase=(True,'m2','With European belt routing'), faaApproved=(True,'m2'), noRethread=(True,'m2'),
   harnessPositions=(25,'m2','Headrest positions'), strollerCompat=('Clicks onto Vista and Cruz; adapters for Minu and Ridge','m2'),
   fmvss213a=(True,'m2'), noAddedFr=(True,'m2'), materials=('Fabric free from flame-retardant chemicals; GREENGUARD Gold; removable, washable seat fabric','m2'),
   warranty=('Product lifetime warranty','m2'), status=('Newer version out','st','The Mesa V3, 2025'))),
 'uppababy-aria': dict(
  name='UPPAbaby Aria', brand='UPPAbaby', model='Aria (first version)', subtype='Infant',
  summary="The first Aria, before the V2. A 6 lb carrier on a 12.6 lb base with a load leg and an anti-rebound panel, for 4 to 30 lb and up to 30 in.",
  # UPPAbaby has replaced the first Aria's own page with the V2's, so this points at its manuals.
  productUrl='https://uppababy.com/support/manuals/',
  retailers=[{'name':"Bloomingdale's",'url':'https://www.bloomingdales.com/shop/product/uppababy-aria-v1-infant-car-seat?ID=5038307'}],
  sources=dict(bl=BL_ARIA, st=STR_ARIA),
  specs=dict(widthIn=(17,'bl'), dimsIn=([25.8,17,23.7],'bl','Carrier'), carrierWeightLb=(6,'bl','Without canopy and insert'), baseWeightLb=(12.6,'bl'),
   rearFacingLb=([4,30],'bl'), rearFacingMaxHeightIn=(30,'bl'),
   installMethods=('Base with auto-retracting LATCH, or the carrier without the base','bl'), latch=(True,'bl'), loadLeg=(True,'bl'),
   antiRebound=(True,'bl','Anti-Rebound+ Panel'), baseIncluded=(True,'bl'), installNoBase=(True,'bl'), faaApproved=(True,'bl'), noRethread=(True,'bl'),
   reclinePositions=(4,'bl'), strollerCompat=('Vista and Cruz directly; Minu and Ridge with adapters','bl'),
   sideImpact=('Side impact protection with energy-absorbing EPP foam','bl'), noAddedFr=(True,'bl'), coverWashable=(True,'bl','Seat and canopy fabrics'),
   materials=('Flame-retardant-free DualTech fabrics; GREENGUARD Gold','bl'), warranty=('Lifetime','bl'), includes=('Carrier and base','bl'),
   releasedYear=(2024,'st'), lineSinceYear=(2024,'st'), status=('Newer version out','st','The Aria V2, 2025'))),
 'nuna-rava-next': dict(
  name='Nuna RAVA next', brand='Nuna', model='RAVA next', subtype='Convertible', previousVersion='nuna-rava',
  summary="The follow-up to the RAVA, out since January 2026. Rear-facing to 50 lb with the seat belt, forward-facing to 65, and 26.5 lb to lift.",
  productUrl=RN,
  retailers=[{'name':'Modern Nursery','url':MN_RN},{'name':'Albee Baby','url':'https://www.albeebaby.com/products/nuna-rava-next-convertible-car-seat-caviar'},{'name':'Babylist','url':'https://www.babylist.com/gp/nuna-rava-next/78885/2811881'}],
  sources=dict(rn=RN, mn=MN_RN, vs=MN_VS, pr='https://www.prnewswire.com/news-releases/nuna-expands-its-premium-car-seat-portfolio-with-the-launch-of-the-rava-next-convertible-car-seat-302655408.html', nl='https://nunababy.com/usa/car-seats'),
  specs=dict(priceUsd=(580,'mn',"Modern Nursery's regular price",D), releasedYear=(2026,'pr','January 7, 2026'), replaces=('RAVA','vs'), status=('Current','nl'),
   whatChanged=('Certified to FMVSS 213a and 213b, adds a side impact seat insert; lower-anchor install and recline counts also changed','vs'),
   widthIn=(21,'rn','At its widest setting; 19 in at the narrowest'), dimsIn=([23,21,32],'rn','Largest setting. Nuna lists L 21.5 to 23, W 19 to 21, H 26 to 32 in'), weightLb=(26.5,'rn'),
   rearFacingLb=([5,50],'rn','With the seat belt; 5 to 35 lb with the lower anchors'), rearFacingMaxHeightIn=(49,'rn','From 18 in'),
   forwardFacingLb=([30,65],'rn','With the seat belt; 30 to 40 lb with the lower anchors'), forwardFacingMaxHeightIn=(49,'rn','From 34 in'),
   expirationYears=(10,'vs','From the date of manufacture'), installMethods=('Seat belt, or push-on lower anchors; integrated tether forward-facing','rn'), latch=(True,'rn'),
   faaApproved=(True,'rn'), harnessPositions=(10,'rn','Headrest positions'), noRethread=(True,'mn'), fmvss213a=(True,'rn'), sideImpact=('Side impact protection pods','rn'),
   frame=('Steel-reinforced frame and belt path','rn'), noAddedFr=(True,'rn'), coverWashable=(True,'rn'),
   materials=('No added fire-retardant chemicals; fabrics and inserts are machine washable','rn'), includes=('Infant head and body inserts, cup holders','mn'))),
 'nuna-revv-maxx': dict(
  name='Nuna REVV maxx', brand='Nuna', model='REVV maxx', subtype='Convertible', previousVersion='nuna-revv',
  summary="The REVV with higher limits: rear-facing to 40 lb instead of 30, forward-facing to 65 instead of 40. It still spins 360 degrees in both directions.",
  productUrl=RM, retailers=[{'name':'Nuna','url':RM}],
  sources=dict(rm=RM, alb=ALB_RM, nl='https://nunababy.com/usa/car-seats'),
  specs=dict(priceUsd=(800,'nl','Same regular price at Albee Baby that day',D), status=('Current','nl'),
   whatChanged=('Higher weight and height limits, 11 headrest positions instead of 10, an anti-rebound panel instead of a bar, two larger cup holders','alb'),
   widthIn=(23.5,'rm','At its widest setting; 18.5 in at the narrowest'), dimsIn=([26,23.5,30],'rm','Largest setting. Nuna lists L 25 to 26, W 18.5 to 23.5, H 23.5 to 30 in'),
   weightLb=(30.6,'rm','Without inserts or pads (about 2 lb more with them)'),
   rearFacingLb=([5,40],'rm','With the seat belt; 5 to 30 lb with the lower anchors'), rearFacingMaxHeightIn=(43,'rm','From 18 in'),
   forwardFacingLb=([30,65],'rm','With the seat belt; 30 to 35 lb with the lower anchors'), forwardFacingMaxHeightIn=(49,'rm','From 34 in'),
   installMethods=('Seat belt or lower anchors; installs once for both directions','rm'), latch=(True,'rm'), rotating=(True,'rm','One-hand 360° in both directions'),
   antiRebound=(True,'rm','Built-in anti-rebound panel'), faaApproved=(False,'alb','Albee Baby, from the REVV maxx manual'),
   harnessPositions=(11,'rm','Headrest positions'), fmvss213a=(True,'rm'), sideImpact=('Aeroflex side impact protection pods','rm'),
   frame=('Steel-reinforced shell','rm'), noAddedFr=(True,'rm'), coverWashable=(True,'rm'),
   materials=('No added fire-retardant chemicals; merino wool infant inserts; machine-washable soft goods','rm'))),
 'doona-x': dict(
  name='Doona X Car Seat & Stroller', brand='Doona', model='Doona X', subtype='Infant', previousVersion='doona-plus',
  summary="Doona's next generation of the car seat that turns into a stroller. The stroller now reclines in three positions, and the seat weighs 19.6 lb.",
  productUrl=DX, retailers=[{'name':'Babylist','url':BL_DX},{'name':'Doona','url':DX}],
  sources=dict(dx=DX, vs=DX_VS, bl=BL_DX),
  specs=dict(priceUsd=(850,'dx',None,D), status=('Current','vs'),
   whatChanged=('Three-position recline as a stroller, headrest and harness adjust together, two handlebar heights instead of one, longer canopy, storage baskets that attach','vs'),
   widthIn=(17.3,'dx'), dimsIn=([28.5,17.3,18],'dx','Folded'), carrierWeightLb=(19.6,'dx','Includes the built-in wheels'),
   rearFacingLb=([4,30],'bl'), rearFacingMaxHeightIn=(32,'dx','From 17 in'), installMethods=('LATCH base','dx'), latch=(True,'dx'),
   antiRebound=(True,'dx','The handlebar doubles as the anti-rebound bar'), baseIncluded=(True,'dx'), faaApproved=(True,'vs'),
   noRethread=(True,'dx'), reclinePositions=(3,'dx','As a stroller'), strollerCompat=('It is the stroller: the wheels fold out of the seat','bl'),
   coverWashable=(True,'bl'), includes=('LATCH base, infant insert, vehicle seat protector','dx')),
  addOns=[('Rain cover', 50, 'dx', D), ('Winter cover', 85, 'dx', D), ('Footmuff', 145, 'dx', D), ('Storage basket', 75, 'dx', D),
   ('Pack & Go basket', 130, 'dx', D), ('Essentials bag', 75, 'dx', D), ('Travel bag', 60, 'dx', D), ('Padded travel bag', 125, 'dx', D)]),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', D)
    _v.setdefault('lastChecked', D)

EXTRA = {
 'uppababy-mesa-v3': dict(previousVersion='uppababy-mesa-v2'),
 'uppababy-aria-v2': dict(previousVersion='uppababy-aria',
  summary="A 6 lb carrier on a base with a load leg and an anti-rebound panel. Clicks straight onto a Vista, Cruz or Kona."),
}
