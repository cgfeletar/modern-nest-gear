CATEGORY = 'strollers'
PRODUCTS = {
 'graco-modes-nest': dict(
  name='Graco Modes Nest', brand='Graco', model='Modes Nest', subtype='Full-size',
  summary="A 23 lb full-size stroller whose seat flattens into a pramette, so no separate bassinet. The seat sits at three heights. We haven't found folded dimensions with a clear orientation yet.",
  productUrl='https://www.babylist.com/gp/graco-modes-nest-stroller/17815/1317036',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/graco-modes-nest-stroller/17815/1317036'}],
  sources=dict(bl='https://www.babylist.com/gp/graco-modes-nest-stroller/17815/1317036', bl2='https://babylist.com/gp/graco-modes-nest-travel-system/16765/2260528', bl3='https://www.babylist.com/gp/graco-modes-nest-travel-system-and-carry-cot-bundle/87446/3718782', bl4='https://www.babylist.com/gp/graco-modes-nest-stroller-and-gomax-baseless-infant-car-seat-bundle/87440/3704901'),
  specs=dict(weightLb=(23,'bl'), seatLimitLb=(50,'bl2'), childHeightMaxIn=(45,'bl2'), selfStanding=(True,'bl'),
   flatForNewborn=('Yes, seat converts to a pramette','bl3'), carSeatCompat=('Graco click-connect seats such as SnugRide and GoMax, no adapter','bl4'))),
 'nuna-triv-next': dict(
  name='Nuna TRIV next', brand='Nuna', model='TRIV next', subtype='Compact',
  summary="An 18.4 lb stroller with a full-size feel and a fold that stands up. Nuna recommends a PIPA car seat until about 6 months, since the seat doesn't lie flat.",
  productUrl='https://nunababy.com/usa/triv-next-stroller?color_ref=16693',
  retailers=[{'name':'Pottery Barn Kids','url':'https://www.potterybarnkids.com/products/nuna-triv-next-stroller/'},{'name':'Babylist','url':'https://www.babylist.com/gp/nuna-triv-next/35739/2903041'}],
  sources=dict(nuna='https://nunababy.com/usa/triv-next-stroller?color_ref=16693', pbk='https://www.potterybarnkids.com/products/nuna-triv-next-stroller/', bl='https://www.babylist.com/gp/nuna-triv-next-stroller/35739/1349506', bl2='https://babylist.com/gp/nuna-triv-next-stroller/35739/2127167'),
  specs=dict(weightLb=(18.4,'pbk','Without insert, arm bar and canopy (about 2.6 lb more with them)'), foldedIn=([24,22.5,15],'nuna'), unfoldedIn=([33.5,22.5,42.25],'nuna'),
   seatLimitLb=(50,'pbk'), basketLimitLb=(10,'pbk'), selfStanding=(True,'nuna'), suspension=('All-wheel','bl2'), wheels=('Rubber, foam-filled','pbk'),
   flatForNewborn=('No. Nuna recommends a PIPA car seat until about 6 months','nuna'), carSeatCompat=('Nuna PIPA series, ring adapter included','nuna')),
  conflicts=[('unfoldedIn',[37,22.5,42.25],'pbk')]),
 'bob-alterrain-pro': dict(
  name='BOB Gear Alterrain Pro', brand='BOB Gear', model='Alterrain Pro', subtype='Jogging',
  summary="A jogging stroller with air-filled 16 in rear tires, a hand brake and the tallest handlebar range we list: 31 to 48 in. It's also heavy, at 32.3 lb.",
  productUrl='https://bobgear.com/alterrain-pro',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-81607638'},{'name':'REI','url':'https://rei.com/product/174791/bob-gear-alterrain-pro-jogging-stroller-black'}],
  sources=dict(bob='https://bobgear.com/alterrain-pro', sell='https://bobgear.com/s/2019_BOB_Sellsheets_AlterrainPro_US.pdf', albee='https://www.albeebaby.com/collections/jogging-strollers/products/bob-alterrain-pro-single-jogging-stroller-black', albee2='https://www.albeebaby.com/collections/sale/products/bob-alterrain-pro-single-jogging-stroller-black', loc='https://www.locally.com/product/794151/bob-gear-alterrain-pro-jogging-stroller', pbk='https://www.potterybarnkids.com/products/bob-gear-alterrain-pro-jogging-stroller/', pump='https://www.pumpstation.com/collections/strollers-1/products/bobgear-alterrainpro'),
  specs=dict(weightLb=(32.3,'albee'), foldedIn=([39.3,25.5,16],'albee','Wheels on; 33 × 21.5 × 13 in with wheels off'), unfoldedIn=([46,25.5,45.5],'loc'),
   handlebarMinIn=(31,'albee'), handlebarMaxIn=(48,'albee'), seatLimitLb=(75,'albee2'), childHeightMaxIn=(44,'albee2'),
   oneHandFold=(True,'pbk'), selfStanding=(True,'pbk'), suspension=('SmoothShox','bob'), wheels=('Air-filled: 12 in front, 16 in rear','albee2'),
   flatForNewborn=('No. Seat from 8 weeks for walking and 8 months for jogging; from birth with an adapter and infant car seat','sell'),
   carSeatCompat=('Britax, Chicco, Graco and others, with BOB adapter (sold separately)','pump'))),
}
