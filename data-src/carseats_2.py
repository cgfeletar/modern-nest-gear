CATEGORY = 'car-seats'
PRODUCTS = {
 'graco-turbobooster-2-0': dict(
  name='Graco TurboBooster 2.0', brand='Graco', model='TurboBooster 2.0 Highback', subtype='Booster',
  summary="A 9.8 lb highback booster that's 16.7 in wide and turns into a backless one. No LATCH: the seat belt holds it and your kid in.",
  productUrl='https://www.gracobaby.com/shop/car-seats/belt-positioning-booster-car-seats/turbobooster-2.0-highback-booster/SP_2678611.html',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-88882630'}],
  sources=dict(gt='https://www.gracobaby.com/shop/car-seats/belt-positioning-booster-car-seats/turbobooster-2.0-highback-booster/SP_2678611.html', tgt='https://www.target.com/p/graco-turbo-booster-2-0-highback-booster-seat/-/A-88882630', tgt2='https://www.target.com/p/-/A-88882630', tgt3='https://www.target.com/p/product/-/A-88882630'),
  specs=dict(widthIn=(16.73,'gt'), dimsIn=([9.09,16.73,29.39],'gt','Listed as depth 9.09, width 16.73, height 29.39 in'), weightLb=(9.81,'gt'),
   boosterLb=([40,100],'gt'), boosterMaxHeightIn=(57,'tgt','Highback from 43 in, answered by Graco on Target'),
   ageRange=('Ages 4 to 10; backless mode 40 to 100 lb and up to 57 in','tgt2','Answered by Graco on Target'),
   installMethods=('Vehicle seat belt','tgt3','Answered by Graco on Target'), latch=(False,'tgt3','The TurboBooster 2.0 LX version adds LATCH'))),
 'chicco-kidfit-cleartex-plus': dict(
  name='Chicco KidFit ClearTex Plus', brand='Chicco', model='KidFit ClearTex Plus', subtype='Booster',
  summary="A 17 in wide, 10 lb highback booster with quick-release LATCH, so it stays put when your kid isn't in it and comes out with one hand.",
  productUrl='https://www.chiccousa.com/shop-our-products/car-seats/booster/kidfit-cleartex-plus-2-in-1-belt-positioning-booster-car-seat/79627.html',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-86496379'}],
  sources=dict(kf='https://www.chiccousa.com/shop-our-products/car-seats/booster/kidfit-cleartex-plus-2-in-1-belt-positioning-booster-car-seat---reef/06079627620070.html', kfd='https://www.chiccousa.com/shop-our-products/car-seats/booster/kidfit-cleartex-plus-2-in-1-belt-positioning-booster-car-seat---drift/00079627120070.html', tkf='https://www.target.com/p/product/-/A-85294254'),
  specs=dict(widthIn=(17,'kf'), dimsIn=([17,17,26],'kf'), weightLb=(10,'kf'), boosterLb=([40,100],'kf','High back; backless 40 to 110 lb'), boosterMaxHeightIn=(57,'kf','From 44 in'),
   ageRange=('At least 4 years; 44 to 57 in','tkf','Answered by Chicco on Target'), installMethods=('Quick-release LATCH with SuperCinch tightener, plus the vehicle belt','kfd'), latch=(True,'kf'),
   reclinePositions=(2,'kf'), materials=('100% polyester seat pad; no added fire retardants, PFAS, BPA or phthalates','kfd'), includes=('2 dishwasher-safe cup holders','kfd'))),
 'clek-oobr': dict(
  name='Clek Oobr', brand='Clek', model='Oobr', subtype='Booster',
  summary="A 20 lb full-back booster with rigid LATCH, a steel base and a recline. Splits into a 10 lb backless booster later.",
  productUrl='https://clekinc.com/products/oobr',
  retailers=[{'name':'Albee Baby','url':'https://www.albeebaby.com/collections/clek-sale/products/clek-oobr-high-back-belt-positioning-booster-car-seat-edge-ziip'}],
  sources=dict(ob='https://clekinc.com/products/oobr', obw='https://www.clekinc.com/oobr'),
  specs=dict(widthIn=(20,'ob','With the drink-thingy'), weightLb=(20,'ob','10 lb in backless mode'), boosterLb=([40,100],'ob','Same in backless mode'), boosterMaxHeightIn=(57,'ob','From 43.3 in'),
   ageRange=('4+ years recommended; 43.3 to 57 in','ob'), expirationYears=(9,'ob'), installMethods=('Rigid LATCH, plus the vehicle belt','ob'), latch=(True,'ob'),
   frame=('High-impact copolymer frame with a steel base sub-frame','ob'), materials=('No brominated or chlorinated flame retardants; polyester or wool blend fabrics by color','ob'),
   warranty=('Lifetime extended warranty','ob'), includes=('Drink-thingy (cup holder)','ob'))),
 'britax-highpoint': dict(
  name='Britax Highpoint', brand='Britax', model='Highpoint 2-Stage', subtype='Booster',
  summary="The tall-kid booster: high back mode fits kids up to 63 in and 120 lb, about as far as boosters go.",
  productUrl='https://us.britax.com/shop/car-seats/highpoint-2-stage-belt-positioning-booster-seat',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-87183152'},{'name':'Albee Baby','url':'https://www.albeebaby.com/collections/big-kid-upgrades-boosters-beds/products/britax-highpoint-2-stage-belt-positioning-booster-car-seat-gray-ombre'}],
  sources=dict(bh='https://us.britax.com/shop/car-seats/highpoint-2-stage-belt-positioning-booster-seat', albh='https://www.albeebaby.com/collections/big-kid-upgrades-boosters-beds/products/britax-highpoint-2-stage-belt-positioning-booster-car-seat-gray-ombre', bcbh='https://www.babycubby.com/products/britax-highpoint-2-stage-booster', tbh='https://www.target.com/p/-/A-87460577'),
  specs=dict(widthIn=(21.5,'bcbh','Maximum width'), weightLb=(12,'albh'), boosterLb=([40,120],'bh','High back; backless 48 to 120 lb'), boosterMaxHeightIn=(63,'bh','High back from 44 in; backless 46 to 63 in'),
   expirationYears=(10,'bh'), installMethods=('Quick-Push lower connectors, plus the vehicle belt','bh'), latch=(True,'bh'),
   faaApproved=(False,'tbh','Britax on Target: not FAA certified, because planes have lap belts only'),
   sideImpact=('Seat shell, foam-lined headrest and side cushions','bh'), materials=('SafeWash cover, machine wash and dry; no added FR chemicals','bh'), warranty=('1 year limited','bh'))),
 'nuna-aace': dict(
  name='Nuna AACE', brand='Nuna', model='AACE', subtype='Booster',
  summary="A roomy 15.6 lb booster with an 8-position recline, 3 seat depths and side impact pods. Wide, at 22.5 in.",
  productUrl='https://nunababy.com/usa/aace-high-back-booster-seat',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/nuna-aace-booster/15865/2903602'},{'name':'Pottery Barn Kids','url':'https://potterybarnkids.com/products/nuna-aace-fr-free-booster-seat'}],
  sources=dict(na='https://nunababy.com/usa/aace-high-back-booster-seat'),
  specs=dict(widthIn=(22.5,'na','Headrest at its highest; 21.5 in at its lowest'), dimsIn=([15,22.5,33],'na','Headrest at its highest'), weightLb=(15.6,'na'),
   boosterLb=([40,110],'na','High back; no back 50 to 120 lb'), boosterMaxHeightIn=(60,'na','From 43 in'), ageRange=('High back at least 4 years; no back at least 5 years','na'),
   installMethods=('Lower anchor connectors, plus the vehicle belt','na'), latch=(True,'na'), reclinePositions=(8,'na'), sideImpact=('Side impact protection pods','na'),
   materials=('Washable knit; no added fire retardant chemicals; GREENGUARD Gold','na'), includes=('AACE starter kit with a dishwasher-safe cup holder','na'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-06')
