CATEGORY = 'strollers'
BD = 'https://www.bobgear.com/revolution-flex-30-duallie'
TUD = 'https://www.thule.com/en-us/strollers/double-jogging-strollers/thule-urban-glide-3-double-_-10101978'
TUD2 = 'https://www.thule.com/en-us/strollers/double-jogging-strollers/thule-urban-glide-3-double-_-10101998'
DK = 'https://www.bugaboo.com/jp-en/strollers/bugaboo-donkey-6-double/bugaboo-donkey-6-double-stroller-black-base-moon-grey-fabrics-moon-grey-sun-canopy-PV007876.html'
BJD = 'https://www.babyjogger.com/strollers/city-mini-gt2-double-stroller/SAP_2104205.html'
PRODUCTS = {
 'bob-revolution-flex-3-duallie': dict(
  name='BOB Gear Revolution Flex 3.0 Duallie', brand='BOB Gear', model='Revolution Flex 3.0 Duallie', subtype='Double',
  summary="The side-by-side version of BOB's jogger: 50 lb per seat, the same 9-position handlebar (34.5 to 48 in), and 30.5 in wide, so measure your doorways.",
  productUrl=BD,
  retailers=[{'name':'REI','url':'https://rei.com/product/178727/bob-gear-revolution-flex-30-duallie-jogging-stroller'},{'name':'Babylist','url':'https://www.babylist.com/gp/bob-gear-revolution-flex-3-0-duallie-double-jogging-stroller/16605/338315'}],
  sources=dict(bd=BD),
  specs=dict(weightLb=(33.1,'bd'), seatLimitLb=(50,'bd','Per seat; 100 lb total'), childHeightMaxIn=(44,'bd'), ageRange=('8 weeks (walking) or 8 months (jogging) to 50 lb per seat; from birth with a car seat (walk only)','bd'),
   foldedIn=([40,30.5,17.5],'bd','Wheels on; 33 × 30.5 × 12 in with wheels off'), unfoldedIn=([48,30.5,45],'bd'), handlebarMinIn=(34.5,'bd'), handlebarMaxIn=(48,'bd'),
   seatWidthIn=(12.5,'bd'), seatBackIn=(20,'bd'), frontWheelIn=(12,'bd'), rearWheelIn=(16,'bd'), wheels=('Air-filled, all-terrain; rear wheels remove','bd'),
   suspension=('Mountain bike-style','bd'), brakes=('Foot parking brake','bd'), recline=('Near-flat to upright, one hand','bd'), harness=('5-point, no-rethread','bd'),
   canopy=('UPF 50+, reflective, magnetic peekaboo windows','bd'), carSeatCompat=('BOB Gear, Britax, Chicco and Graco, with adapter (sold separately)','bd'),
   materials=('Aluminum frame, water-resistant canvas fabric','bd'))),
 'thule-urban-glide-3-double': dict(
  name='Thule Urban Glide 3 Double', brand='Thule', model='Urban Glide 3 Double', subtype='Double',
  summary="A side-by-side all-terrain double with air-filled tires and a twist hand brake. Thule says it fits through a 31.5 in doorway.",
  productUrl=TUD2,
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/thule-urban-glide-3-double/47017/2687778'}],
  sources=dict(tud=TUD, tud2=TUD2, tnz='https://www.thule.com/en-nz/strollers/double-jogging-strollers/thule-urban-glide-3-double-_-10101998', ttr='https://www.thule.com/en-tr/strollers/double-jogging-strollers/thule-urban-glide-3-double-_-10101998', tae='https://www.thule.com/en-ae/strollers/double-jogging-strollers/thule-urban-glide-3-double-_-10101998'),
  specs=dict(weightLb=(35.3,'tud'), seatLimitLb=(49,'tud','Per seat; 100 lb total'), foldedIn=([34.6,31.1,13.4],'tud'),
   ageRange=('Birth with Thule bassinet or car seat adapter (sold separately); 49 lb per seat','tnz'), wheels=('Air-filled; swivel front wheel locks','tnz'),
   brakes=('Twist hand brake','tae'), recline=('Stepless, each seat on its own','tnz'), harness=('Padded 5-point, magnetic buckle','tud2'),
   canopy=('Separate full-coverage canopies, ventilated, peekaboo window','ttr'), oneHandFold=(True,'ttr'), selfStanding=(True,'ttr'),
   bassinet=('Sold separately','tnz'), materials=('Aluminum frame, steel and nylon parts, polyester cover','tud'))),
 'bugaboo-donkey-6': dict(
  name='Bugaboo Donkey 6', brand='Bugaboo', model='Donkey 6', subtype='Single to double',
  summary="A single that widens into a side-by-side double in three clicks. It's 23.6 in wide as a single and 29.1 in as a double, with a 33 lb basket.",
  productUrl=DK,
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/bugaboo-donkey-6-stroller/80444/2903103'}],
  sources=dict(dk=DK, dks='https://www.bugaboo.com/jp-en/strollers/bugaboo-donkey-6-single/bugaboo-donkey-6-2-in-1--stroller-black-base-cocoa-brown-fabrics-cocoa-brown-sun-canopy-PV007843.html', dkd='https://www.bugaboo.com/jp-en/strollers/bugaboo-donkey-6-double/bugaboo-donkey-6-double-stroller-black-base-cocoa-brown-fabrics-cocoa-brown-sun-canopy-PV007859.html', bldk='https://www.babylist.com/gp/bugaboo-donkey-6-stroller/80444/2903103', bldk2='https://www.babylist.com/gp/bugaboo-donkey-6-stroller/80444/2903102', bldk3='https://www.babylist.com/gp/bugaboo-donkey-6-stroller/80444/2903108'),
  specs=dict(weightLb=(33.7,'bldk','With seat'), seatLimitLb=(50,'bldk','Per seat'), basketLimitLb=(33,'dk','Listed as 15 kg'),
   reversibleSeat=(True,'dk'), recline=('Reclinable, each seat','dk'), selfStanding=(True,'bldk2'), convertsToDouble=(True,'dks','Side by side, with sibling seat (sold separately)'),
   wheels=('Extra large, all-terrain','dks'), bassinet=('Included','bldk2'), includes=('Seat, bassinet with mattress, sun canopy, bumper bar, basket, side bag','bldk2'),
   materials=('60% recycled aluminum, organic cotton lining, vegan leather grips','dkd'), carSeatCompat=('Yes, with adapters (sold separately)','bldk3'))),
 'baby-jogger-city-mini-gt2-double': dict(
  name='Baby Jogger City Mini GT2 Double', brand='Baby Jogger', model='City Mini GT2 Double', subtype='Double',
  summary="A side-by-side double with never-flat rubber tires and Baby Jogger's pull-strap fold. 50 lb per seat, and 29.25 in wide.",
  productUrl=BJD,
  retailers=[{'name':'Target','url':'https://www.target.com/p/baby-jogger-city-mini-gt2-double-stroller-jet-black/-/A-79811251'},{'name':'Babylist','url':'https://www.babylist.com/gp/baby-jogger-city-mini-gt2-double-stroller/17846/352733'}],
  sources=dict(bjd=BJD, bjd2='https://www.babyjogger.com/strollers/shop-all-strollers/double-strollers/baby-jogger-city-mini-gt2-all-terrain-double-stroller/SAP_2104205.html', blgt='https://www.babylist.com/gp/baby-jogger-city-mini-gt2-double-stroller/17846/352733', blgt2='https://babylist.com/gp/baby-jogger-city-mini-gt2-double-stroller/17846/352734', blgt3='https://www.babylist.com/gp/baby-jogger-city-mini-gt2-double-stroller/17846/352733.md', tgtgt='https://www.target.com/p/baby-jogger-city-mini-gt2-double-stroller-jet-black/-/A-79811251', pbkgt='https://www.potterybarnkids.com/products/baby-jogger-city-mini-gt2-double-stroller/', kohgt='https://www.kohls.com/product/prd-6495396/baby-jogger-city-mini-gt2-all-terrain-double-stroller.jsp?prdPV=42', bloomgt='https://www.bloomingdales.com/shop/product/p?ID=4607456'),
  specs=dict(weightLb=(36.5,'blgt'), seatLimitLb=(50,'blgt','Per seat; 100 lb total'), ageRange=('Birth to 5 years; 50 lb per seat','tgtgt'),
   foldedIn=([14.75,29.25,31.75],'blgt2','Listed as 31.75 H × 29.25 W × 14.75 L'), unfoldedIn=([40.7,29.25,42.25],'blgt2','Listed as 42.25 H × 29.25 W × 40.7 L'),
   frontWheelIn=(8.5,'pbkgt'), rearWheelIn=(8.5,'pbkgt'), wheels=('Forever-air rubber, never go flat','bjd2'), suspension=('All-wheel','bjd2'),
   canopy=('UV 50+, full coverage, magnetic peekaboo windows','blgt3'), foldType=('One step: pull the straps in the seats','blgt'),
   carSeatCompat=('Most Britax, Cybex, Graco and Maxi-Cosi, with adapters (sold separately)','blgt'), materials=('Polyester, metal','kohgt'),
   warranty=('Limited lifetime on the frame','bloomgt')),
  conflicts=[('weightLb', 35.9, 'tgtgt')]),
}
