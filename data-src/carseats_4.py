CATEGORY = 'car-seats'
PRODUCTS = {
 'graco-snugride-snugfit-35-dlx': dict(
  name='Graco SnugRide SnugFit 35 DLX', brand='Graco', model='SnugRide SnugFit 35 DLX', subtype='Infant',
  summary="Graco's popular infant seat: a 9.8 lb carrier, an anti-rebound bar on the base, and a click-in fit with Graco strollers.",
  productUrl='https://www.gracobaby.com/shop/car-seats/infant-car-seats/snugride-snugfit-35-dlx-infant-car-seat/SP_332433.html',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/-/A-85599432'},{'name':'Babylist','url':'https://www.babylist.com/gp/graco-snugride-snugfit-35-dlx-infant-car-seat/20467/529536'}],
  sources=dict(gs='https://www.gracobaby.com/shop/car-seats/infant-car-seats/snugride-snugfit-35-dlx-infant-car-seat/SP_332433.html', gsa='https://www.gracobaby.com/car-seats/infant-car-seats/snugride-snugfit-35-dlx-infant-car-seat/SAP_2120493.html', gsb='https://www.gracobaby.com/shop/car-seats/infant-car-seats/snugride-snugfit-35-dlx-infant-car-seat/SAP_2120493.html', tgs='https://www.target.com/p/-/-/A-85599432', blgs='https://www.babylist.com/gp/graco-snugride-snugfit-35-dlx-infant-car-seat/20467/529536'),
  specs=dict(widthIn=(17.5,'gs'), dimsIn=([27.5,17.5,25.5],'gs','On the base'), carrierWeightLb=(9.8,'gs'), baseWeightLb=(7.44,'blgs'),
   rearFacingLb=([4,35],'tgs'), rearFacingMaxHeightIn=(32,'tgs'), installMethods=('Base with LATCH or seat belt','tgs'), latch=(True,'tgs'),
   antiRebound=(True,'gsa'), baseIncluded=(True,'tgs'), noRethread=(True,'tgs'), reclinePositions=(5,'blgs'),
   strollerCompat=('Clicks into Graco strollers','gsb')),
  conflicts=[('rearFacingLb',[4,30],'blgs')]),
 'clek-liing': dict(
  name='Clek Liing', brand='Clek', model='Liing', subtype='Infant',
  summary="A 16.9 in wide infant seat on a heavy base with rigid LATCH, a 13-position metal load leg and 7 recline positions. The carrier is 9 lb; the base is 17.",
  recall='resolved', recallUrl='https://static.nhtsa.gov/odi/rcl/2021/RCONL-21C006-7514.pdf',
  recallNote='Two 2021 recalls cover older Liing seats (model LG19U1): 21C006 for a canopy support that could break off (made before September 15, 2020) and 21C007 for labels that could peel (made before February 22, 2021). Clek sends free replacement parts. The model and date are on the seat label.',
  productUrl='https://clekinc.com/products/liing',
  retailers=[{'name':'Albee Baby','url':'https://www.albeebaby.com/collections/romer-infant-car-seats/products/clek-liing-2024-lightweight-infant-car-seat-with-load-leg-railroad-ziip'}],
  sources=dict(cl='https://clekinc.com/products/liing'),
  specs=dict(widthIn=(16.9,'cl'), dimsIn=([27.7,16.9,26.8],'cl','Carrier'), carrierWeightLb=(9,'cl','Newborn insert removed'), baseWeightLb=(17,'cl'),
   rearFacingLb=([4,30],'cl'), rearFacingMaxHeightIn=(32,'cl'), ageRange=('From newborn','cl'), expirationYears=(9,'cl'),
   installMethods=('Base with rigid LATCH or belt tensioner; carrier alone with a European belt path','cl'), latch=(True,'cl'), loadLeg=(True,'cl','13 positions, metal'),
   baseIncluded=(True,'cl'), faaApproved=(True,'cl'), reclinePositions=(7,'cl'), sideImpact=('Two-piece energy-absorbing shell lined with EPP foam','cl'),
   strollerCompat=('Many strollers, with the stroller brand\'s own adapter','cl'),
   materials=('FR-free, PFAS-free, machine-washable covers','cl'), warranty=('Lifetime extended warranty','cl'), includes=('Base with load leg, headrest and newborn body support','cl'))),
 'britax-willow-s': dict(
  name='Britax Willow S', brand='Britax', model='Willow S', subtype='Infant',
  summary="A 9.2 lb carrier with an Alpine base that uses ClickTight, so a seat belt install is mostly closing a lid.",
  productUrl='https://us.britax.com/shop/car-seats/willow-s-infant-car-seat-with-alpine-base',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-89285453'},{'name':'Babylist','url':'https://www.babylist.com/gp/britax-willow-s-infant-car-seat-with-alpine-base/42121/3571759'}],
  sources=dict(bwf='https://us.britax.com/support/faq/infant-car-seats', bwt='https://us.britax.com/shop/travel-systems/willow-brook-s-travel-system', bbbw='https://Buybuybaby.Com/products/britax-willow-s-infant-car-seat-with-alpine-base', blw='https://babylist.com/gp/britax-willow-s-infant-car-seat-with-alpine-base/42121/1627968', blw2='https://www.babylist.com/gp/britax-willow-s-infant-car-seat-with-alpine-base/42121/3571759'),
  specs=dict(widthIn=(16.9,'bbbw'), dimsIn=([28.1,16.9,24.11],'bbbw'), carrierWeightLb=(9.2,'bwt'), baseWeightLb=(10.2,'bwt'),
   rearFacingLb=([4,30],'bwf'), rearFacingMaxHeightIn=(32,'bwf'), installMethods=('Alpine base with ClickTight seat belt install','blw2'),
   antiRebound=(True,'blw','Stability bar'), baseIncluded=(True,'blw2'), noRethread=(True,'bbbw'), reclinePositions=(4,'bbbw'),
   materials=('SafeWash fabrics; naturally flame-retardant','blw'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-06')
