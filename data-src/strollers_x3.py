CATEGORY = 'strollers'
GZ = 'https://www.cybex-online.com/en/us/p/10077350.html'
PR = 'https://www.cybex-online.com/en/us/p/st-pl-priam-5.html'
TUG = 'https://www.thule.com/en-us/strollers/jogging-strollers/thule-urban-glide-3-_-10101992'
BAL = 'https://bobgear.com/alterrain-pro'
BFX = 'https://www.bobgear.com/revolution-flex-30'
EXTRA = {
 'cybex-gazelle-s': dict(productUrl='https://www.cybex-online.com/en/us/p/st-go-gazelle-s.html',
  sources=dict(gz=GZ, pbkg='https://www.potterybarnkids.com/products/cybex-gazelle-s-2-stroller/'),
  specs=dict(ageRange=('3 months to about 4 years (50 lb); from birth with cot or infant car seat','gz'), recline=('Near-flat','gz'), reversibleSeat=(True,'pbkg'),
   canopy=('XXL, extendable, UPF 50+, mesh window','gz'), suspension=('All-wheel, with frame shock absorption','pbkg'), bassinet=('Gazelle S Cot sold separately','gz'),
   foldType=('Folds with one or two seats attached','gz'), materials=('All-aluminum frame, leatherette handlebar and bumper bar','pbkg'),
   includes=('Shopping basket, shopper, bumper bar, canopy, car seat adapters, cup holder, rain cover','gz'))),
 'cybex-priam': dict(
  sources=dict(cyp=PR),
  specs=dict(ageRange=('Birth to about 4 years (55 lb); cot or infant car seat for newborns','cyp'), frontWheelIn=(7.25,'pbk'), rearWheelIn=(12.25,'pbk'),
   wheels=('Large wheels; two-wheel mode for stairs and sand','cyp'), recline=('Near-flat','cyp'), reversibleSeat=(True,'cyp'), harness=('One-pull','cyp'),
   canopy=('XL, extra-extendable, UPF 50+','cyp'), bassinet=('Priam Fold Lux Carry Cot sold separately','cyp'),
   includes=('Bumper bar, basket, car seat adapters, rain cover, cup holder','cyp'))),
 'thule-shine': dict(
  sources=dict(dil='https://www.dillards.com/p/THULE-SHINE-LIGHTWEIGHT-STROLLER--CUPHOLDER-BUNDLE/519445735', bls='https://babylist.com/gp/thule-shine-stroller/25844/1216620', bls2='https://babylist.com/gp/thule-shine-stroller/25844/1216618', bloomsh='https://www.bloomingdales.com/shop/product/p?ID=4393431', albs='https://www.albeebaby.com/thule-shine-stroller-black.html', tca='https://www.thule.com/en-ca/strollers/compact-strollers/thule-shine-_-11400204'),
  specs=dict(ageRange=('Birth to 48.5 lb with newborn accessories (sold separately)','dil'), wheels=('Solid foam rubber','bls'), brakes=('Foot parking brake','bloomsh'),
   canopy=('XL, extendable','albs'), bassinet=('Thule Shine Bassinet sold separately','dil'), materials=('PVC, BPA, lead and latex free','bloomsh'),
   includes=('Bumper bar, rain cover','bls2'), foldType=('One hand; handlebar slides to adjust','tca'))),
 'thule-urban-glide-3': dict(
  sources=dict(tug=TUG),
  specs=dict(ageRange=('Birth to 49 lb with Thule bassinet or car seat adapter (sold separately)','tug'), rearWheelIn=(16,'tug'), wheels=('Air-filled; swivel front wheel locks','tug'),
   brakes=('Twist hand brake','tug'), recline=('Adjustable','tug'), harness=('Padded 5-point, magnetic buckle','tug'), canopy=('Full coverage, ventilated, reflective, peekaboo window','tug'),
   foldType=('One hand; stands','tug'), bassinet=('Sold separately','tug'), materials=('Aluminum frame, steel and nylon parts, polyester cover','tug'))),
 'bob-alterrain-pro': dict(
  sources=dict(bal=BAL),
  specs=dict(ageRange=('8 weeks (walking) or 8 months (jogging) to 75 lb','bal'), seatWidthIn=(14.5,'bal'), seatBackIn=(20,'bal'), frontWheelIn=(12,'bal'), rearWheelIn=(16,'bal'),
   wheels=('Air-filled, all-terrain','bal'), brakes=('Hand brake and parking brake','bal'), recline=('Near-flat, one hand','bal'), harness=('5-point, no-rethread','bal'),
   canopy=('All-weather, water-resistant, UPF 50+, peekaboo window','bal'), foldType=('One hand, one step; stands','bal'),
   materials=('Aluminum frame, water-resistant seat and basket','bal'))),
 'bob-revolution-flex-3': dict(
  sources=dict(bfx=BFX),
  specs=dict(ageRange=('8 weeks (walking) or 8 months (jogging) to 75 lb','bfx'), seatWidthIn=(14.5,'bfx'), seatBackIn=(20,'bfx'), frontWheelIn=(12,'bfx'), rearWheelIn=(16,'bfx'),
   wheels=('Air-filled, all-terrain; rear wheels remove','bfx'), brakes=('Foot parking brake','bfx'), recline=('Near-flat to upright, one hand','bfx'), harness=('5-point, no-rethread','bfx'),
   canopy=('UPF 50+, reflective','bfx'), materials=('Aluminum frame, water-resistant canvas fabric','bfx'))),
}
