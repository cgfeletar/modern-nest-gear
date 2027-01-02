CATEGORY = 'wagons'
D = '2026-12-31'
PRODUCTS = {
 'evenflo-pivot-xplore': dict(
  name='Evenflo Pivot Xplore All-Terrain Stroller Wagon', brand='Evenflo', model='Pivot Xplore All-Terrain Stroller Wagon', subtype='2-seat',
  summary="A two-kid wagon that you push like a stroller or pull like a wagon. It weighs 34.7 lb and folds to 16 in deep, so measure the trunk before you promise anyone the zoo.",
  productUrl='https://evenflo.com/s/evenflo/wagon/pivot-xplore.html',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/evenflo-pivot-xplore-all-terrain-stroller-wagon/15595/495146'},],
  manualUrl='http://images.salsify.com/image/upload/s--PgE44LBp--/nocnxqnzqnb4oxkfrqhz.pdf',
  sources=dict(ev='https://evenflo.com/s/evenflo/wagon/pivot-xplore.html', evs='https://evenflo.com/products/pivot-xplore-all-terrain-stroller-wagon-support', evm='http://images.salsify.com/image/upload/s--PgE44LBp--/nocnxqnzqnb4oxkfrqhz.pdf'),
  specs=dict(weightLb=(34.7,'ev'), priceUsd=(399.99,'ev',None,D), foldedIn=([39,27.5,16],'ev','Listed as 27.5 W x 16 D x 39 H. Evenflo\'s support page repeats the unfolded size by mistake'),
   unfoldedIn=([45,27.5,39],'ev'), seatLimitLb=(55,'evm'), totalLimitLb=(110,'ev'), childHeightMaxIn=(39,'evm'), ageRange=('6 months to 5 years','ev','The manual adds that the child must sit up unassisted with good neck control'),
   harnessPoints=(3,'evm'), pushAndPull=(True,'ev'), wheels=('All-terrain','ev'), canopyIncluded=(True,'evs'), canopy=('UPF 50+','evs'),
   selfStanding=(True,'evs'), cupHolder=(True,'evs','2 cup holders'), takesCarSeat=(True,'evs','Adapter sold separately'), carSeatCompat=('With the toddler seat and car seat adapter, both sold separately. Evenflo doesn\'t list which car seats fit','evs'), warranty=('90 days, limited','ev'))),
 'evenflo-pivot-xplore-dreamz': dict(
  name='Evenflo Pivot Xplore Dreamz Stroller Wagon', brand='Evenflo', model='Pivot Xplore Dreamz', subtype='2-seat',
  summary="The Pivot Xplore with a bassinet insert in the box. Read the fine print on that name, though: the insert starts at 6 months, not birth.",
  productUrl='https://www.evenflo.com/products/pivot-xplore-dreamz-stroller-wagon',
  retailers=[{'name':'Babylist','url':'https://babylist.com/gp/evenflo-pivot-xplore-dreamz-all-terrain-stroller-wagon-with-bassinet-insert/46023/1818728'}],
  manualUrl='http://images.salsify.com/image/upload/s--N2zGTF8o--/xrjqnt37wcrxfpgblaxj.pdf',
  sources=dict(ed='https://www.evenflo.com/products/pivot-xplore-dreamz-stroller-wagon', edm='http://images.salsify.com/image/upload/s--N2zGTF8o--/xrjqnt37wcrxfpgblaxj.pdf'),
  specs=dict(weightLb=(37,'ed'), priceUsd=(499.99,'ed',None,D), foldedIn=([39,27.5,21.5],'ed','Listed as 27.5 W x 21.5 D x 39 H'), unfoldedIn=([45,27.5,39],'ed'),
   seatLimitLb=(55,'edm'), totalLimitLb=(110,'ed'), childHeightMaxIn=(39,'edm'), ageRange=('6 months to 5 years','ed','The manual adds that the child must sit up unassisted with good neck control'), harnessPoints=(3,'edm'), wheels=('All-terrain','ed'),
   canopyIncluded=(True,'ed'), canopy=('2 canopies','ed'), basketIncluded=(True,'ed'), snackTray=(True,'ed'), takesCarSeat=(True,'ed'), carSeatCompat=('Evenflo says it takes an infant car seat but doesn\'t list which ones','ed'),
   takesBassinet=(True,'ed','Insert included'), bassinet=('Bassinet insert included, from 6 months. Stop using it at 33 lb','edm'),
   includes=('Wagon frame, 2 canopies, storage basket, bassinet insert, snack tray','ed'), warranty=('90 days, limited','ed'))),
 'wonderfold-w2-elite-pro': dict(
  name='WonderFold W2 Elite Pro Stroller Wagon', brand='WonderFold', model='W2 Elite Pro', subtype='2-seat',
  summary="Two raised seats that recline, come out, and face in or out. It holds 200 lb in all and weighs 45.2 lb before anyone climbs in, so plan on lifting with your legs.",
  manualUrl='https://online.flipbuilder.com/wonderfold/xubq/',
  productUrl='https://wonderfold.com/products/w2-elite-pro-double-stroller-wagon-2-seater',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/wonderfold-wagon-w2-elite-pro-stroller-wagon/71174/2351345'}],
  sources=dict(w2='https://wonderfold.com/products/w2-elite-pro-double-stroller-wagon-2-seater', bw2='https://www.babylist.com/gp/wonderfold-wagon-w2-elite-pro-stroller-wagon/71174/2351345.md', w2m='https://online.flipbuilder.com/wonderfold/xubq/'),
  specs=dict(weightLb=(45.2,'w2'), weightIncludes=('With seats','w2'), priceUsd=(499,'w2',None,D), foldedIn=([44.5,25,20],'bw2','Listed as 25 W x 20 D x 44.5 H'),
   unfoldedIn=([48,25,54],'bw2'), seatLimitLb=(50,'w2'), totalLimitLb=(200,'w2'), childHeightMaxIn=(40,'w2m'), ageRange=('6 months+','w2'), harnessPoints=(5,'w2'),
   seatsRecline=(True,'w2'), seatsRemovable=(True,'w2'), seating=('Face in or out','w2'), wheels=('All-terrain; front wheels swivel or lock','w2'),
   brakes=('Foot brake with red and green lock indicators','w2'), canopyIncluded=(True,'w2'), canopy=('UPF 50+, removable, with roll-out shade and mesh','w2'),
   basketIncluded=(True,'w2'), includes=('Seats with harness pads, wheels, canopy, rear basket, baseboard, pull strap','w2'), strollerStandard=(True,'w2','WonderFold lists ASTM F833-21'))),
 'wonderfold-w4-elite-pro': dict(
  name='WonderFold W4 Elite Pro Stroller Wagon', brand='WonderFold', model='W4 Elite Pro', subtype='4-seat',
  summary="Two bench seats, four harnesses and a 300 lb total limit. At 51 lb and 42 in tall when folded, it wants a big trunk.",
  manualUrl='https://online.flipbuilder.com/wonderfold/oumv/',
  productUrl='https://wonderfold.com/products/w4-elite-pro-quad-stroller-wagon-4-seater',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/wonderfold-wagon-w4-elite-pro-stroller-wagon/71173/2351344'},{'name':'Albee Baby','url':'https://www.albeebaby.com/collections/wonderfold-4-seater-wagons/products/wonderfold-w4-elite-pro-4-seater-stroller-wagon-charcoal-gray'}],
  sources=dict(w4m='https://online.flipbuilder.com/wonderfold/oumv/', w4='https://wonderfold.com/products/w4-elite-pro-quad-stroller-wagon-4-seater', dl='https://www.dillards.com/p/wonderfold-w4-elite-pro-4-seater-stroller-wagon/520049339', al='https://www.albeebaby.com/collections/wonderfold-4-seater-wagons/products/wonderfold-w4-elite-pro-4-seater-stroller-wagon-charcoal-gray'),
  specs=dict(weightLb=(51,'w4'), weightIncludes=('With seats','w4'), priceUsd=(599,'w4',None,D), foldedIn=([42,29,19],'dl','Listed as 42 H x 29 W x 19 D'),
   unfoldedIn=([49,29,52.5],'dl'), benchLimitLb=(99,'w4m','For the two kids sharing a bench, per the manual. The product page says 99 lb "per seat", meaning the bench'),
   totalLimitLb=(300,'w4'), childHeightMaxIn=(40,'w4m'), ageRange=('6 months+','w4'), harnessPoints=(5,'al'), wheels=('All-terrain; front wheels swivel or lock','w4'), suspension=('Yes','w4'),
   canopyIncluded=(True,'w4'), canopy=('UPF 50+','w4'), basketIncluded=(True,'w4'), includes=('Bench seats with harness pads, wheels, canopy, rear basket, baseboard, pull strap','w4'),
   strollerStandard=(True,'w4','WonderFold lists ASTM F833-21'), materials=('100% polyester','dl'), warranty=('1 year','al'))),
 'baby-trend-expedition': dict(
  name='Baby Trend Expedition 2-in-1 Stroller Wagon', brand='Baby Trend', model='Expedition 2-in-1', subtype='2-seat',
  summary="Flip the handle and it goes from pushed stroller to pulled wagon. Two seats, trays for you and the kids, and a list price near the low end of this page.",
  productUrl='https://babytrend.com/products/expedition-2-in-1-stroller-wagon-liberty-midnight',
  retailers=[{'name':'Target','url':'https://www.target.com/p/baby-trend-expedition-2-in-1-stroller-wagon/-/A-86496377'},{'name':'Baby Trend','url':'https://babytrend.com/products/expedition-2-in-1-stroller-wagon-liberty-midnight'}],
  manualUrl='https://babytrend.com/cdn/shop/files/WG01XXXB_2L_040423.1_EX.pdf?v=4316118178864415850',
  sources=dict(bt='https://babytrend.com/products/expedition-2-in-1-stroller-wagon-liberty-midnight', btm='https://babytrend.com/cdn/shop/files/WG01XXXB_2L_040423.1_EX.pdf?v=4316118178864415850'),
  specs=dict(weightLb=(37.88,'bt'), priceUsd=(219.99,'bt',None,D), foldedIn=([45,26.25,18.5],'bt','Listed as 26.25 x 45 x 18.5'), unfoldedIn=([48,26.25,43],'bt','Listed as 26.25 x 48 x 43'),
   seatLimitLb=(55,'btm'), totalLimitLb=(110,'btm','Includes accessories'), ageRange=('6 months+, sitting up unassisted','btm'), harnessPoints=(3,'bt'), pushAndPull=(True,'bt'),
   frontWheelIn=(8,'bt'), rearWheelIn=(11,'bt'), canopyIncluded=(True,'bt'), canopy=('UPF 50+, with mosquito netting','bt'), cupHolder=(True,'bt'), snackTray=(True,'bt'),
   takesCarSeat=(True,'bt','Adapter sold separately'), carSeatCompat=('With Baby Trend\'s stroller wagon adapter, sold separately','bt'), materials=('100% polyester','bt')),
  addOns=[('Stroller Wagon Infant Car Seat Adapter', 59.99, 'bt', D, 'To use an infant car seat')]),
 'baby-trend-expedition-lte': dict(
  name='Baby Trend Expedition LTE 2-in-1 Stroller Wagon', brand='Baby Trend', model='Expedition LTE 2-in-1', subtype='2-seat',
  summary="The lighter Expedition, at 24.5 lb. The limits are lighter too: 45 lb per kid and 94 lb in all, bags and snacks included.",
  productUrl='https://babytrend.com/collections/all/products/expedition-lte-2-in-1-stroller-wagon',
  retailers=[{'name':'Babylist','url':'https://babylist.com/gp/baby-trend-expedition-lte-2-in-1-stroller-wagon/88155/3920152'}],
  manualUrl='https://babytrend.com/cdn/shop/files/WG02XXXA_CW02XXXA_3L_092324.pdf?v=5471754621939575464',
  sources=dict(lt='https://babytrend.com/collections/all/products/expedition-lte-2-in-1-stroller-wagon', ltm='https://babytrend.com/cdn/shop/files/WG02XXXA_CW02XXXA_3L_092324.pdf?v=5471754621939575464'),
  specs=dict(weightLb=(24.5,'lt'), priceUsd=(169.99,'lt',None,D), foldedIn=([42,27.5,15.5],'lt','Listed as 27.5 x 42 x 15.5'), unfoldedIn=([39.75,27.5,40.88],'lt','Listed as 27.5 x 39.75 x 40.88'),
   seatLimitLb=(45,'ltm'), totalLimitLb=(94,'ltm','Includes accessories'), ageRange=('6 months+, sitting up unassisted','ltm'), harnessPoints=(3,'lt'), pushAndPull=(True,'lt'),
   frontWheelIn=(7,'lt'), rearWheelIn=(9,'lt'), canopyIncluded=(True,'lt'), canopy=('Ratcheting, with extended visors','lt'), cupHolder=(True,'lt','2 for parents, 2 for kids'), materials=('100% polyester','lt'))),
 'radio-flyer-voya-2-seat': dict(
  name='Radio Flyer Voya 2.0 2-Seat Stroller Wagon', brand='Radio Flyer', model='Voya 2.0 2-Seat (3994Z)', subtype='2-seat',
  summary="The little red wagon company's take on a stroller wagon, with 5-point harnesses. It's 30 lb bare, or 34.1 lb once the canopy, tray and bags go on.",
  productUrl='https://www.radioflyer.com/products/voya-2-seat-stroller-wagon',
  retailers=[{'name':'Radio Flyer','url':'https://www.radioflyer.com/products/voya-2-seat-stroller-wagon'},{'name':'Abt','url':'https://www.abt.com/Radio-Flyer-Voya-2.0-2-Seat-Stroller-Wagon-in-Black-3994Z/p/243715.html'}],
  sources=dict(rf='https://www.radioflyer.com/products/voya-2-seat-stroller-wagon', abt='https://www.abt.com/Radio-Flyer-Voya-2.0-2-Seat-Stroller-Wagon-in-Black-3994Z/p/243715.html'),
  specs=dict(weightLb=(30,'rf','34.1 lb with accessories'), weightIncludes=('Wagon without accessories','rf'), priceUsd=(389,'rf',None,D),
   foldedIn=([32,21.5,16.25],'abt','Abt lists this as the folded chassis: 32 H x 16.25 W x 21.5 D'), unfoldedIn=([39,21.5,42],'rf'),
   totalLimitLb=(120,'rf'), ageRange=('6 months+, or birth with the car seat adapter','rf'), harnessPoints=(5,'rf'), frontWheelIn=(8,'abt'), rearWheelIn=(10,'abt'), wheels=('All-terrain','rf'),
   canopyIncluded=(True,'rf'), canopy=('Removable, UV protection','rf'), basketIncluded=(True,'rf','Rear storage bag'), cupHolder=(True,'rf'), snackTray=(True,'rf'),
   takesCarSeat=(True,'rf','Adapter sold separately'), carSeatCompat=('Some Graco, Nuna, Britax and Cybex seats, with the Voya adapter (sold separately). Radio Flyer has a guide by model','rf'),
   includes=('Snack tray, rear storage bag, cup holders, canopy, front storage pockets','rf'), warranty=('1 year limited, 2 years if registered','abt')),
  addOns=[('Voya Car Seat Adapter', 59.99, 'rf', D, 'To use an infant car seat')]),
 'radio-flyer-voya-4-seat': dict(
  name='Radio Flyer Voya 4-Seat Stroller Wagon', brand='Radio Flyer', model='Voya 4-Seat (3979Z)', subtype='4-seat',
  summary="Room for four with a 250 lb total limit, and the wagon itself is 40.1 lb. The canopy, snack tray and storage bag come in the box.",
  productUrl='https://www.radioflyer.com/products/voya-4-seat-stroller-wagon',
  retailers=[{'name':'Radio Flyer','url':'https://www.radioflyer.com/products/voya-4-seat-stroller-wagon'},{'name':'Zola','url':'https://www.zola.com/shop/product/radioflyer_voya_2.0_4seat_stroller_wagon'}],
  sources=dict(rf4='https://www.radioflyer.com/products/voya-4-seat-stroller-wagon'),
  specs=dict(weightLb=(40.1,'rf4','45.5 lb with accessories'), weightIncludes=('Wagon without accessories','rf4'), priceUsd=(489,'rf4',None,D), unfoldedIn=([40.5,29,42],'rf4'),
   totalLimitLb=(250,'rf4'), ageRange=('6 months+, or birth with the car seat adapter','rf4'), harnessPoints=(5,'rf4'), wheels=('All-terrain','rf4'), brakes=('Rear parking brake','rf4'),
   canopyIncluded=(True,'rf4'), canopy=('Removable, UPF 50','rf4'), basketIncluded=(True,'rf4','Rear storage bag'), cupHolder=(True,'rf4'), snackTray=(True,'rf4'),
   takesCarSeat=(True,'rf4','Adapter sold separately'), carSeatCompat=('Some Graco, Nuna, Britax and Cybex seats, with the Voya adapter (sold separately). Radio Flyer has a guide by model','rf4'),
   includes=('Snack tray, rear storage bag, cup holders, canopy, front storage pockets','rf4')),
  addOns=[('Voya Car Seat Adapter', 69.99, 'rf4', D, 'To use an infant car seat')]),
 'jeep-wrangler-stroller-wagon': dict(
  name='Jeep Wrangler Stroller Wagon', brand='Jeep', model='Wrangler Stroller Wagon by Delta Children (60001)', subtype='2-seat',
  summary="The Jeep that doesn't need gas. The infant car seat adapter comes in the box, which most wagons here charge extra for. It's 45.5 lb, so it's no lightweight.",
  productUrl='https://deltachildren.com/products/jeep-wrangler-stroller-wagon',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-76429219'},{'name':'Delta Children','url':'https://www.deltachildren.com/collections/wagons/products/jeep-wrangler-stroller-wagon'}],
  manualUrl='https://cdn.shopify.com/s/files/1/0522/6912/1736/files/60001-Jeep-Wrangler-Stroller-Wagon-IM-V18_11292022.pdf?v=1685998758',
  sources=dict(jm='https://cdn.shopify.com/s/files/1/0522/6912/1736/files/60001-Jeep-Wrangler-Stroller-Wagon-IM-V18_11292022.pdf?v=1685998758', jw='https://deltachildren.com/products/jeep-wrangler-stroller-wagon'),
  specs=dict(weightLb=(45.5,'jw'), priceUsd=(319.99,'jw',None,D), foldedIn=([38,29,22],'jw','Listed as 29 W x 38 H x 22 D'), unfoldedIn=([45,29,46],'jw','With canopy; 35 in tall without it'),
   seatLimitLb=(55,'jm'), totalLimitLb=(110,'jm'), childHeightMaxIn=(42,'jm'), ageRange=('6 months+, or birth with the included adapter','jw'), harnessPoints=(5,'jw'), wheels=('Airless, all-terrain','jw'), suspension=('Rear wheels','jw'),
   brakes=('One-step parking brake','jw'), canopyIncluded=(True,'jw'), canopy=('Removable, UV-blocking, with pull-down shades','jw'), cupHolder=(True,'jw'),
   takesCarSeat=(True,'jm','Adapter included. The manual says never to seat a child in the second seat while the adapter is in use'), carSeatCompat=('Adapter included. Graco SnugRide Click Connect 30, 35 and 40; Evenflo Nurture and Embrace; Britax B-Safe 35; Chicco KeyFit 30','jw'))),
 'jeep-wrangler-deluxe-4-seater': dict(
  name='Jeep Wrangler Deluxe 4 Seater Stroller Wagon', brand='Jeep', model='Wrangler Deluxe 4 Seater by Delta Children', subtype='4-seat',
  summary="Four seats, 5-point harnesses and a large cooler bag that hooks on the front, back or side. At 56.7 lb, it's the tailgate of stroller wagons.",
  productUrl='https://www.deltachildren.com/collections/wagons/products/jeep-wrangler-deluxe-4-seater-stroller-wagon-by-delta-children',
  retailers=[{'name':'Delta Children','url':'https://www.deltachildren.com/collections/wagons/products/jeep-wrangler-deluxe-4-seater-stroller-wagon-by-delta-children'},{'name':'Babylist','url':'https://www.babylist.com/gp/delta-children-jeep-wrangler-deluxe-4-seater-stroller-wagon/55786/2095381'}],
  sources=dict(j4='https://www.deltachildren.com/collections/wagons/products/jeep-wrangler-deluxe-4-seater-stroller-wagon-by-delta-children'),
  specs=dict(weightLb=(56.7,'j4'), priceUsd=(599.99,'j4','Grey Shadow. The Black and Green color is listed at $529.99',D), foldedIn=([43.5,29.6,29.6],'j4'), unfoldedIn=([44.5,30.5,49],'j4','Delta also shows 42 x 30.25 x 51 on the same page'),
   totalLimitLb=(200,'j4'), childHeightMaxIn=(42,'j4'), ageRange=('6 months until 42 in tall','j4'), harnessPoints=(5,'j4'), frontWheelIn=(8,'j4'), rearWheelIn=(12,'j4'), wheels=('Puncture-proof','j4'), suspension=('Shock-absorbing wheels','j4'),
   canopyIncluded=(True,'j4'), canopy=('Removable, UV protection, roll-down mesh screens','j4'), takesCarSeat=(True,'j4','Adapter sold separately'),
   carSeatCompat=('With the Wagon 5-in-1 Car Seat Adapter, sold separately','j4'), includes=('Large cooler bag','j4')),
  addOns=[('Wagon 5-in-1 Car Seat Adapter', 49.99, 'j4', D, 'To use an infant car seat')]),
 'gladly-family-anthem2': dict(
  name='Gladly Family Anthem2 Stroller Wagon', brand='Gladly Family', model='Anthem2 Deluxe 5-Point', subtype='2-seat',
  summary="Two kids, 5-point harnesses, two big canopies. The frame barely shrinks end to end when folded (41 in either way), but it drops to 16 in tall.",
  productUrl='https://gladlyfamily.com/collections/award-winning-stroller-wagons/products/anthem2%E2%84%A2-deluxe-5-point-stroller-wagon-in-electricsilver',
  retailers=[{'name':'Gladly Family','url':'https://gladlyfamily.com/collections/award-winning-stroller-wagons/products/anthem2%E2%84%A2-deluxe-5-point-stroller-wagon-in-electricsilver'}],
  sources=dict(gal='https://www.albeebaby.com/collections/gladly-family/products/gladly-family-anthem2-all-terrain-2-seater-stroller-wagon-neon-indigo', g2='https://gladlyfamily.com/collections/award-winning-stroller-wagons/products/anthem2%E2%84%A2-deluxe-5-point-stroller-wagon-in-electricsilver', gw='https://www.walmart.com/ip/seort/2244620847', ga='https://gladlyfamily.com/collections/award-winning-stroller-wagons/products/anthem-duo-adapter'),
  specs=dict(weightLb=(40,'gw','From Walmart\'s Anthem2 listing; Gladly doesn\'t list it'), priceUsd=(549.99,'g2',None,D), foldedIn=([41,25,16],'g2'), unfoldedIn=([41,25.5,21.5],'g2'),
   seatLimitLb=(50,'g2'), totalLimitLb=(150,'g2'), handlebarMaxIn=(42.5,'g2'), harnessPoints=(5,'g2'), wheels=('All-terrain, never flat','g2'), canopyIncluded=(True,'g2'), canopy=('2 XL canopies','g2'),
   basketIncluded=(True,'g2','Removable'), cupHolder=(True,'g2'), takesCarSeat=(True,'g2','Adapter sold separately'),
   carSeatCompat=('With the Anthem Duo Adapter (sold separately, holds 2): Graco SnugLock 30 and 35, Nuna Pipa and Pipa Lite, UPPAbaby Mesa, Clek Liing, Chicco KeyFit 30 and 35, Chicco Fit2 and others','ga'), warranty=('1 year','g2')),
  conflicts=[('weightLb', 37, 'gal')],
  addOns=[('Anthem Duo Adapter', 49.99, 'ga', D, 'To use an infant car seat')]),
 'gladly-family-anthem4': dict(
  name='Gladly Family Anthem4 Stroller Wagon', brand='Gladly Family', model='Anthem4 Deluxe', subtype='4-seat',
  summary="Seats four and weighs 42 lb. It folds to 15 in tall but stays 41 x 30 in the other ways, so think pancake, not suitcase.",
  productUrl='https://gladlyfamily.com/products/anthem4%E2%84%A2-deluxe-4-seater-all-terrain-wagon-stroller-in-neonindigo',
  retailers=[{'name':'Gladly Family','url':'https://gladlyfamily.com/products/anthem4%E2%84%A2-deluxe-4-seater-all-terrain-wagon-stroller-in-neonindigo'},],
  sources=dict(g4='https://gladlyfamily.com/products/anthem4%E2%84%A2-deluxe-4-seater-all-terrain-wagon-stroller-in-neonindigo', ga='https://gladlyfamily.com/collections/award-winning-stroller-wagons/products/anthem-duo-adapter'),
  specs=dict(weightLb=(42,'g4'), priceUsd=(699.99,'g4',None,D), foldedIn=([41,30,15],'g4'), unfoldedIn=([41,30,22.5],'g4'), seatLimitLb=(50,'g4'), totalLimitLb=(250,'g4'), handlebarMaxIn=(42.5,'g4'),
   harnessPoints=(5,'g4'), wheels=('All-terrain, never flat','g4'), canopyIncluded=(True,'g4'), canopy=('2 XL canopies','g4'), takesCarSeat=(True,'g4','Adapter sold separately'),
   carSeatCompat=('With the Anthem Duo Adapter (sold separately, holds 2): Graco SnugLock 30 and 35, Nuna Pipa and Pipa Lite, UPPAbaby Mesa, Clek Liing, Chicco KeyFit 30 and 35, Chicco Fit2 and others','ga'),
   materials=('Welded aluminum frame','g4'), warranty=('1 year','g4')),
  addOns=[('Anthem Duo Adapter', 49.99, 'ga', D, 'To use an infant car seat')]),
 'larktale-caravan-coupe-v2': dict(
  name='Larktale Caravan Coupe V2 Stroller Wagon', brand='Larktale', model='Caravan Coupe V2', subtype='2-seat',
  summary="A drop-down footwell for short legs and a handlebar that goes from 28 to 43 in for tall and short grown-ups. Each seat takes a kid up to 65 lb, and the rain cover is included.",
  productUrl='https://larktale.com/products/caravan-coupe-v2-compact-stroller-wagon',
  retailers=[{'name':'Target','url':'https://www.target.com/p/larktale-caravan-coupe-v2-compact-stroller-wagon/-/A-92613315'},{'name':'Babylist','url':'https://www.babylist.com/gp/larktale-caravan-coupe-v2-stroller-wagon/52213/1965826'}],
  sources=dict(lk='https://larktale.com/products/caravan-coupe-v2-compact-stroller-wagon', lh='https://www.larktale.com/', lb='https://www.babylist.com/gp/larktale-caravan-coupe-v2-stroller-wagon/52213/1965826'),
  specs=dict(weightLb=(39.8,'lk'), priceUsd=(649.99,'lh',None,D), foldedIn=([38,25,15],'lk','Listed as 15 x 25 x 38'), unfoldedIn=([49.5,25,42.5],'lk'), seatLimitLb=(65,'lk'), totalLimitLb=(152,'lk'),
   ageRange=('6 months+','lk'), handlebarMinIn=(28,'lk'), handlebarMaxIn=(43,'lk'), wheels=('Rubber, non-flat','lk'), suspension=('All wheels','lb'), canopyIncluded=(True,'lk'), canopy=('Two canopies with zip-out mesh panels','lb'),
   basketIncluded=(True,'lb'), cupHolder=(True,'lk'), rainCover=(True,'lk'), takesCarSeat=(True,'lk','Adapter sold separately'), carSeatCompat=('Maxi-Cosi, Nuna and Clek infant seats, with adapters sold separately','lk'),
   includes=('Sun canopies, stroller organizer, storage console, storage basket, cup holder, rain cover','lb'), warranty=('2 years, limited','lb'))),
 'keenz-viva-4': dict(
  name='Keenz VIVA 4 Stroller Wagon', brand='Keenz', model='VIVA 4-Passenger', subtype='4-seat',
  summary="Four raised seats, face to face, with a 326 lb total limit for kids and gear. Pop the wheels off and the folded height drops from 17.7 to 8.3 in.",
  productUrl='https://keenz.us/products/keenz-viva-4-passenger-stroller-wagon-big-adventures-made-compact',
  retailers=[{'name':'Keenz','url':'https://keenz.us/products/keenz-viva-4-passenger-stroller-wagon-big-adventures-made-compact'}],
  sources=dict(kz='https://keenz.us/products/keenz-viva-4-passenger-stroller-wagon-big-adventures-made-compact', kc='https://keenz.us/pages/comparison-chart'),
  specs=dict(weightLb=(55.1,'kz'), priceUsd=(399.99,'kz',None,D), foldedIn=([39.8,30.9,17.7],'kz','With wheels. 37.8 x 27.2 x 8.3 with the wheels off'), interiorIn=([33.5,21.5,17.3],'kz'),
   seatLimitLb=(55,'kz'), totalLimitLb=(326,'kz','Children and gear'), ageRange=('6 months+','kz'), handlebarMaxIn=(42.5,'kz'), pushAndPull=(True,'kz'), frontWheelIn=(7.9,'kz'), rearWheelIn=(11.2,'kz'), wheels=('EVA foam','kc'),
   brakes=('Rear foot brake','kz'), harnessPoints=(5,'kz'), seatsRecline=(False,'kc','Keenz\'s comparison chart leaves it out for the VIVA and lists it for the MOOV'), seating=('Face to face','kz'),
   canopyIncluded=(True,'kz'), canopy=('Built-in mosquito netting and mesh side windows','kz'), basketIncluded=(True,'kz','Storage bin'), snackTray=(True,'kz','Activity tray'), includes=('Canopy, seats, activity tray, storage bin','kz'),
   strollerStandard=(True,'kz','Keenz says it is tested to ASTM F833-21'))),
 'bombi-waggle': dict(
  name='Bombi Waggle Stroller Wagon', brand='Bombi', model='Waggle 2-Seater', subtype='2-seat',
  summary="A 36.9 lb two-seater that folds down to 24 x 23 x 18 in, one of the smaller folded shapes here. It comes with two canopies and two parent cup holders, because coffee.",
  productUrl='https://bombigear.com/products/wagon',
  retailers=[{'name':'Bombi','url':'https://bombigear.com/products/wagon'}],
  sources=dict(bo='https://bombigear.com/products/wagon'),
  specs=dict(weightLb=(36.9,'bo'), priceUsd=(399,'bo',None,D), foldedIn=([24,23,18],'bo'), unfoldedIn=([38.5,24,24],'bo'), seatLimitLb=(55,'bo'), totalLimitLb=(110,'bo'), ageRange=('6 months+','bo'),
   handlebarMinIn=(34.25,'bo','5 positions'), handlebarMaxIn=(41,'bo'), harnessPoints=(3,'bo'), wheels=('Off-road, never flat','bo'), canopyIncluded=(True,'bo'), canopy=('Two canopies','bo'), cupHolder=(True,'bo'),
   includes=('Frame, padded seats, two canopies, four wheels, two parent cup holders, two child cup holders','bo'), materials=('Oeko-Tex certified fabric from 100% recycled materials','bo'), warranty=('Limited lifetime','bo'))),
 'graco-ready2roll': dict(
  name='Graco Ready2Roll Stroller Wagon', brand='Graco', model='Ready2Roll', subtype='2-seat',
  summary="Bring your Graco infant car seat: the adapters for most of them come with it. Two kids up to 50 lb each, two canopies, and a storage basket that comes off.",
  productUrl='https://www.gracobaby.com/shop/strollers/stroller-wagon/graco-ready2roll-stroller-wagon/SP_4891089.html',
  retailers=[{'name':'Walmart','url':'https://www.walmart.com/ip/17565571601'},{'name':'Target','url':'https://www.target.com/p/graco-baby-stroller-wagon-black/-/A-94415109'}],
  sources=dict(tg='https://www.target.com/p/graco-baby-stroller-wagon-black/-/A-94415109', gr='https://www.gracobaby.com/shop/strollers/stroller-wagon/graco-ready2roll-stroller-wagon/SP_4891089.html', wm='https://www.walmart.com/ip/17565571601'),
  specs=dict(weightLb=(32.85,'gr'), priceUsd=(299.99,'gr',None,D), foldedIn=([30,29,22],'tg','Target lists it as 30 H x 29 W x 22 D'), seatLimitLb=(50,'gr'), totalLimitLb=(100,'gr'), harnessPoints=(3,'gr'), wheels=('All-terrain, never flat','gr'),
   suspension=('Rear wheels','gr'), brakes=('One-tap foot brake','gr'), canopyIncluded=(True,'gr'), canopy=('Two adjustable canopies, UV 50','gr'), basketIncluded=(True,'gr','Detachable'), cupHolder=(True,'gr','On the child tray'), snackTray=(True,'gr'),
   takesCarSeat=(True,'gr','Adapters included'), carSeatCompat=('Most Graco infant car seats, with the included adapters','gr'), warranty=('1 year, limited','wm'))),
 'veer-cruiser': dict(
  name='Veer All-Terrain Cruiser', brand='Veer', model='All-Terrain Cruiser', subtype='2-seat',
  summary='The narrow one: the body is 20 in wide, and it weighs 32.6 lb with the wheels on. It folds to 14 in tall, or 9 in if you pop the wheels off. Canopy not included.',
  productUrl='https://www.goveer.com/cruisers',
  retailers=[{'name': 'Babylist', 'url': 'https://www.babylist.com/gp/veer-all-terrain-cruiser/16064/53959'}, {'name': 'Veer', 'url': 'https://www.goveer.com/cruisers'}],
  manualUrl='https://goveer.com/cdn/shop/files/Cruiser_EN-FR_Web_D00012301.pdf',
  sources={**{'v': 'https://www.goveer.com/cruisers', 'm': 'https://goveer.com/cdn/shop/files/Cruiser_EN-FR_Web_D00012301.pdf', 'cc': 'https://goveer.com/products/cruiser-city'}, 'ca': 'https://goveer.com/products/infant-car-seat-adapter', 'nap': 'https://goveer.com/products/cruiser-nap-system'},
  specs=dict(weightLb=(32.6,'v','24.6 lb with the wheels off'), weightIncludes=('With wheels','v'), priceUsd=(699,'v',None,D), foldedIn=([37,20,14],'v','9 in tall with the wheels off'),
   unfoldedIn=([37,20,23],'v','Body only'), seatLimitLb=(55,'v'), totalLimitLb=(110,'m','For the two children'), ageRange=('6 months+; younger with the car seat adapter or Nap System','m'),
   harnessPoints=(3,'v'), brakes=('One-touch foot brake','v'), oneHandFold=(True,'cc'), warranty=('2 years','v'),
   canopyIncluded=(False,'v','Veer\'s box contents leave it out'), cupHolder=(True,'v','2 cup holders'), snackTray=(True,'v'),
   takesCarSeat=(True,'v','Adapter sold separately'), carSeatCompat=('Graco, Britax, UPPAbaby, Chicco, Cybex, Maxi-Cosi, Nuna, Clek and Peg Perego seats, one at a time, with the adapter for your brand (sold separately)','ca'),
   takesBassinet=(True,'v','Nap System sold separately'), bassinet=('Nap System for 2-seat Cruisers (34 x 20 x 1 in), sold separately: from birth until 20 lb or baby can push up on hands and knees','nap'),
   includes=('2 cup holders, 1 drink and snack tray','v'), soldSeparately=('Infant car seat adapter, Nap System, travel bag, beach wheels','v')),
  addOns=[('Infant Car Seat Adapter', 79, 'ca', D, 'To use an infant car seat'), ('Nap System', 109, 'nap', D, 'For a baby who can\'t push up on hands and knees yet')]),
 'veer-cruiser-xl': dict(
  name='Veer All-Terrain Cruiser XL', brand='Veer', model='All-Terrain Cruiser XL', subtype='4-seat',
  summary='Four seats in a 36.7 lb wagon, which is only about 4 lb more than the two-seat Cruiser. The limit is 55 lb a kid and 220 lb for the whole crew.',
  productUrl='https://goveer.com/products/cruiser-xl',
  retailers=[{'name': 'Babylist', 'url': 'https://www.babylist.com/gp/veer-cruiser-wagon-xl/37757/1428463'}, {'name': 'Veer', 'url': 'https://goveer.com/products/cruiser-xl'}],
  manualUrl='https://cdn.shopify.com/s/files/1/0697/9574/2010/files/Cruiser_XL_EN-FR_Web_D01502301.pdf',
  sources={**{'v': 'https://goveer.com/products/cruiser-xl', 'm': 'https://cdn.shopify.com/s/files/1/0697/9574/2010/files/Cruiser_XL_EN-FR_Web_D01502301.pdf', 'rei': 'https://www.rei.com/product/C10734/veer-all-terrain-cruiser-xl-bundle', 'w': 'https://www.goveer.com/cruisers'}, 'ca': 'https://goveer.com/products/infant-car-seat-adapter', 'nap': 'https://goveer.com/products/cruiser-nap-system'},
  specs=dict(weightLb=(36.7,'v','28.7 lb with the wheels off'), weightIncludes=('With wheels','v'), priceUsd=(799,'v',None,D), foldedIn=([37,24,14],'v','9 in tall with the wheels off'),
   unfoldedIn=([37,24,23],'v','Body only; 28 in wide overall'), seatLimitLb=(55,'v'), totalLimitLb=(220,'m','For all four children'), childHeightMaxIn=(45,'m'), ageRange=('6 months+; younger with the car seat adapter or Nap System','m'),
   harnessPoints=(3,'v'), wheels=('Knobby foam','v'), brakes=('One-touch foot brake','v'), materials=('Aluminum frame, water- and stain-resistant fabric sides','v'), suspension=('Front','v'), frontWheelIn=(12,'rei'), rearWheelIn=(9,'rei'), warranty=('2 years','w'),
   canopyIncluded=(False,'v','Veer\'s box contents leave it out'), cupHolder=(True,'v','2 cup holders'), snackTray=(True,'v'),
   takesCarSeat=(True,'v','Adapter sold separately'), carSeatCompat=('Graco, Britax, UPPAbaby, Chicco, Cybex, Maxi-Cosi, Nuna, Clek and Peg Perego seats, one at a time, with the adapter for your brand (sold separately)','ca'),
   takesBassinet=(True,'v','Nap System sold separately'), bassinet=('Nap System for 4-seat Cruisers (34 x 24 x 1 in), sold separately: from birth until 20 lb or baby can push up on hands and knees','nap'),
   includes=('2 cup holders, 1 drink and snack tray','v'), soldSeparately=('Infant car seat adapter, Nap System, travel bag, beach wheels','v')),
  addOns=[('Infant Car Seat Adapter', 79, 'ca', D, 'To use an infant car seat'), ('Nap System', 119, 'nap', D, 'For a baby who can\'t push up on hands and knees yet')]),
 'veer-cruiser-city': dict(
  name='Veer Cruiser City', brand='Veer', model='Cruiser City', subtype='2-seat',
  summary='Same size and price as the All-Terrain Cruiser, but the swivel wheels sit farthest from the handle, which Veer says makes it push like a regular stroller. Two seats, 32.6 lb.',
  productUrl='https://goveer.com/products/cruiser-city',
  retailers=[{'name': 'Babylist', 'url': 'https://www.babylist.com/gp/veer-cruiser-city/47021/1883286'}, {'name': 'Veer', 'url': 'https://goveer.com/products/cruiser-city'}],
  manualUrl='https://goveer.com/cdn/shop/files/Cruiser_City_EN-FR_Web_D00412303.pdf',
  sources={**{'v': 'https://goveer.com/products/cruiser-city', 'm': 'https://goveer.com/cdn/shop/files/Cruiser_City_EN-FR_Web_D00412303.pdf', 'g': 'https://support.goveer.com/en-US/cruiser-city-459856'}, 'ca': 'https://goveer.com/products/infant-car-seat-adapter', 'nap': 'https://goveer.com/products/cruiser-nap-system'},
  specs=dict(weightLb=(32.6,'v','24.6 lb with the wheels off'), weightIncludes=('With wheels','v'), priceUsd=(699,'v',None,D), foldedIn=([37,20,14],'v','9 in tall with the wheels off'),
   unfoldedIn=([37,20,23],'v','Body only'), seatLimitLb=(55,'v'), totalLimitLb=(110,'m','For the two children. The manual gives 220 lb as the cargo limit with no children aboard'), childHeightMaxIn=(45,'g'), ageRange=('6 months+; younger with the car seat adapter or Nap System','m'),
   harnessPoints=(3,'v'), wheels=('Knobby foam','v'), brakes=('One-touch foot brake','v'), suspension=('Front','v'), oneHandFold=(True,'v'), strollerStandard=(True,'m'), warranty=('2 years','g'),
   canopyIncluded=(False,'v','Veer\'s box contents leave it out'), cupHolder=(True,'v','2 cup holders'), snackTray=(True,'v'),
   takesCarSeat=(True,'v','Adapter sold separately'), carSeatCompat=('Graco, Britax, UPPAbaby, Chicco, Cybex, Maxi-Cosi, Nuna, Clek and Peg Perego seats, one at a time, with the adapter for your brand (sold separately)','ca'),
   takesBassinet=(True,'v','Nap System sold separately'), bassinet=('Nap System for 2-seat Cruisers (34 x 20 x 1 in), sold separately: from birth until 20 lb or baby can push up on hands and knees','nap'),
   includes=('2 cup holders, 1 drink and snack tray','v'), soldSeparately=('Infant car seat adapter, Nap System, travel bag, beach wheels','v')),
  addOns=[('Infant Car Seat Adapter', 79, 'ca', D, 'To use an infant car seat'), ('Nap System', 109, 'nap', D, 'For a baby who can\'t push up on hands and knees yet')]),
 'veer-cruiser-city-xl': dict(
  name='Veer Cruiser City XL', brand='Veer', model='Cruiser City XL', subtype='4-seat',
  summary='The City, stretched to four seats. It folds to the same 37 x 24 x 14 in as the Cruiser XL, with small wheels up front and big ones by the handle.',
  productUrl='https://goveer.com/products/cruiser-city-xl',
  retailers=[{'name': 'REI', 'url': 'https://www.rei.com/product/242802/veer-cruiser-city-xl-4-seater-stroller-wagon'}, {'name': 'Babylist', 'url': 'https://babylist.com/gp/veer-cruiser-city-wagon-xl/61930/1883285'}],
  manualUrl='https://goveer.com/cdn/shop/files/Cruiser_City_XL_EN_FR_Web_D01622303.pdf',
  sources={**{'pdf': 'https://goveer.com/cdn/shop/files/Cruiser_City_XL_EN_FR_Web_D01622303.pdf', 'v': 'https://goveer.com/products/cruiser-city-xl', 'm': 'https://support.goveer.com/en-US/cruiser-city-xl-544127', 'rei': 'https://www.rei.com/product/242802/veer-cruiser-city-xl-4-seater-stroller-wagon'}, 'ca': 'https://goveer.com/products/infant-car-seat-adapter', 'nap': 'https://goveer.com/products/cruiser-nap-system'},
  specs=dict(weightLb=(36.7,'v','28.7 lb with the wheels off'), weightIncludes=('With wheels','v'), priceUsd=(799,'v',None,'2026-12-17'), foldedIn=([37,24,14],'v','9 in tall with the wheels off'),
   unfoldedIn=([37,24,23],'v','Body only; 28 in wide overall'), seatLimitLb=(55,'v'), totalLimitLb=(220,'pdf','For all four children'), childHeightMaxIn=(45,'pdf'), ageRange=('6 months+; younger with the car seat adapter or Nap System','m'),
   harnessPoints=(3,'v'), wheels=('Knobby foam','v'), brakes=('One-touch foot brake','v'), materials=('Aluminum frame, water- and stain-resistant fabric sides','v'), suspension=('Front','v'), frontWheelIn=(8,'rei'), rearWheelIn=(12,'rei'), strollerStandard=(True,'m','Veer says it is made to comply with ASTM F833'), warranty=('2 years','m'),
   canopyIncluded=(False,'v','Veer\'s box contents leave it out'), cupHolder=(True,'v','2 cup holders'), snackTray=(True,'v'),
   takesCarSeat=(True,'v','Adapter sold separately'), carSeatCompat=('Graco, Britax, UPPAbaby, Chicco, Cybex, Maxi-Cosi, Nuna, Clek and Peg Perego seats, one at a time, with the adapter for your brand (sold separately)','ca'),
   takesBassinet=(True,'v','Nap System sold separately'), bassinet=('Nap System for 4-seat Cruisers (34 x 24 x 1 in), sold separately: from birth until 20 lb or baby can push up on hands and knees','nap'),
   includes=('2 cup holders, 1 drink and snack tray','v'), soldSeparately=('Infant car seat adapter, Nap System, travel bag, beach wheels','v')),
  addOns=[('Infant Car Seat Adapter', 79, 'ca', D, 'To use an infant car seat'), ('Nap System', 119, 'nap', D, 'For a baby who can\'t push up on hands and knees yet')]),
 'bob-gear-renegade-wagon': dict(
  name='BOB Gear Renegade Wagon', brand='BOB Gear', model='Renegade Wagon', subtype='3-seat',
  summary="The odd one out, in a good way: three seats, each with its own 5-point harness. It weighs 40 lb and folds to about 42 in long. The canopies come with the bundle, not the plain wagon.",
  productUrl='https://www.bobgear.com/wagon',
  retailers=[{'name':'BOB Gear','url':'https://www.bobgear.com/wagon'},{'name':'ANB Baby','url':'https://www.anbbaby.com/products/bob-gear-renegade-wagon-nightfall'}],
  manualUrl='https://www.bobgear.com/s/P14667800_A_USER-GUIDE_RENEGADE-web.pdf',
  sources=dict(bg='https://www.bobgear.com/wagon', bgm='https://www.bobgear.com/s/P14667800_A_USER-GUIDE_RENEGADE-web.pdf', rei='https://www.rei.com/product/230970/bob-gear-renegade-wagon', bb='https://babylist.com/gp/bob-gear-renegade-stroller-wagon/38465/1496953'),
  specs=dict(weightLb=(40,'rei'), priceUsd=(649.99,'bg','BOB Gear\'s list price, before its sale',D), foldedIn=([41.73,28.61,18.5],'rei'), unfoldedIn=([49.62,28.61,27.83],'rei'),
   seatLimitLb=(55,'bgm'), totalLimitLb=(165,'bgm','Children and luggage together'), childHeightMaxIn=(44,'bgm'), ageRange=('Once a child can sit up unassisted','bgm','The manual gives no age in months. Babylist lists it for 12 months and up'),
   frontWheelIn=(8,'rei'), rearWheelIn=(12,'rei'), wheels=('All-terrain','rei'), suspension=('Yes','bb'), brakes=('One-step foot brake','rei'), harnessPoints=(5,'rei'), pushAndPull=(True,'bb'), oneHandFold=(True,'bb'),
   canopyIncluded=(False,'bb','Babylist says the two canopies come with the bundle version'), cupHolder=(True,'rei','2 cup holders for adults'), snackTray=(True,'rei'),
   includes=('Child snack tray, 2 adult cup holders','rei'), materials=('Welded aluminum frame, water-resistant fabric','bb'), warranty=('5 years on the frame, 1 year on parts and fabric','bgm'))),
}
for _d in PRODUCTS.values():
    _d.setdefault('lastChecked', D); _d.setdefault('recallChecked', D)

# Left out (Caitlyn, Dec 31, 2026): two stores call the BOB Renegade discontinued.
HELD = {k: PRODUCTS.pop(k) for k in ('bob-gear-renegade-wagon',)}

# Second read of every maker's page, Dec 31, 2026: what they do say.
_WF = 'https://www.wonderfold.com/products/car-seat-adapter'
_PP = (True, 'Push like a stroller, pull like a wagon')
_SEEN = {
 'baby-trend-expedition': dict(src='bt', brakes='Yes', snackTray=(True, 'Parent and child trays'), basketIncluded=(False, 'Sold separately')),
 'baby-trend-expedition-lte': dict(src='lt', brakes='Push brakes', takesCarSeat=(True, 'Adapter sold separately'), basketIncluded=(False, 'Sold separately')),
 'bombi-waggle': dict(src='bo', pushAndPull=True, basketIncluded=(False, 'Sold separately'), snackTray=(False, 'Sold separately'), rainCover=(False, 'Sold separately'), takesBassinet=(False, 'Bombi sells a nap mat, not a bassinet')),
 'evenflo-pivot-xplore': dict(src='ev', suspension='Yes'),
 'evenflo-pivot-xplore-dreamz': dict(src='ed', pushAndPull=True, suspension='Yes', brakes='Foot brake', strollerStandard=(True, 'JPMA certified, meets ASTM standards')),
 'gladly-family-anthem2': dict(src='g2', selfStanding=True, snackTray=(True, "Child's tray with two cup holders")),
 'gladly-family-anthem4': dict(src='g4', selfStanding=True, basketIncluded=(True, 'Removable'), cupHolder=(True, '4 for kids, 1 for parents')),
 'graco-ready2roll': dict(src='gr', pushAndPull=(True, 'Rotating handle'), selfStanding=True),
 'jeep-wrangler-stroller-wagon': dict(src='jw', pushAndPull=True, snackTray=(False, 'Sold separately')),
 'jeep-wrangler-deluxe-4-seater': dict(src='j4', brakes='One-step rear foot brake', seatsRemovable=True, cupHolder=(True, '2 for parents'), snackTray=True),
 'keenz-viva-4': dict(src='kz', seatsRemovable=True, cupHolder=(False, "Keenz's comparison chart leaves it out")),
 'larktale-caravan-coupe-v2': dict(src='lk', seatsRecline=True),
 'radio-flyer-voya-2-seat': dict(src='rf', brakes='Rear parking brake', foldsWithSeats=(True, 'Folds with everything still attached')),
 'radio-flyer-voya-4-seat': dict(src='rf4', pushAndPull=True, foldsWithSeats=(True, 'Folds with everything still attached')),
 'veer-cruiser': dict(src='v', pushAndPull=True, suspension='Yes', selfStanding=True, strollerStandard=(True, 'Veer says it meets or exceeds ASTM safety standards'), basketIncluded=(False, 'Sold separately')),
 'veer-cruiser-xl': dict(src='v', pushAndPull=True, oneHandFold=True, selfStanding=True, strollerStandard=(True, 'Veer says it meets or exceeds ASTM safety standards'), basketIncluded=(False, 'Sold separately')),
 'veer-cruiser-city': dict(src='v', pushAndPull=True, selfStanding=True, basketIncluded=(False, 'Sold separately')),
 'veer-cruiser-city-xl': dict(src='v', pushAndPull=True, oneHandFold=True, selfStanding=True, basketIncluded=(False, 'Sold separately')),
 'wonderfold-w2-elite-pro': dict(src='w2', pushAndPull=(True, 'Pull strap included'), selfStanding=True, cupHolder=(False, 'Sold separately'), snackTray=(False, 'Sold separately')),
 'wonderfold-w4-elite-pro': dict(src='w4', pushAndPull=(True, 'Pull strap included'), brakes='One-step foot brake', seatsRecline=True, seatsRemovable=True, selfStanding=True, cupHolder=(False, 'Sold separately'), snackTray=(False, 'Sold separately')),
}
for _k, _e in _SEEN.items():
    _s = _e.pop('src')
    for _f, _v in _e.items():
        PRODUCTS[_k]['specs'].setdefault(_f, (_v[0], _s, _v[1]) if isinstance(_v, tuple) else (_v, _s))

for _k in ('wonderfold-w2-elite-pro', 'wonderfold-w4-elite-pro'):
    _p = PRODUCTS[_k]; _p['sources']['adp'] = _WF
    _p['specs']['takesCarSeat'] = (True, 'adp', 'Adapter sold separately. WonderFold says it fits all its Pro wagons')
    _p['specs'].setdefault('carSeatCompat', ('With an adapter, by brand: Nuna, Cybex, Maxi-Cosi, Clek, Graco, Britax or Chicco', 'adp', 'Check that your exact seat is on the list'))
    _p['addOns'] = _p.get('addOns', []) + [('Car seat adapter', 99.99, 'adp', D, 'To use an infant car seat')]

for _k, _u, _t, _n in (
    ('wonderfold-w2-elite-pro', 'https://wonderfold.com/pages/customer-care', '1 year', None),
    ('baby-trend-expedition', 'https://babytrend.com/pages/limited-warranty', '1 year, limited', None),
    ('baby-trend-expedition-lte', 'https://babytrend.com/cdn/shop/files/WG02XXXA_CW02XXXA_3L_092324.pdf?v=5471754621939575464', '180 days, limited', "From this model's manual. Baby Trend's general policy says 1 year"),
    ('jeep-wrangler-stroller-wagon', 'https://cdn.shopify.com/s/files/1/0522/6912/1736/files/60001-Jeep-Wrangler-Stroller-Wagon-IM-V18_11292022.pdf?v=1685998758', '90 days, limited', None),
    ('jeep-wrangler-deluxe-4-seater', 'https://cdn.shopify.com/s/files/1/0522/6912/1736/files/60008A-XXX_Jeep4SeaterWagon_IM_09052023_V4.pdf', '90 days, limited', None),
    ('radio-flyer-voya-4-seat', 'https://parts.radioflyer.com/warranty-policy', '1 year, limited', '2 years when bought from radioflyer.com')):
    PRODUCTS[_k]['sources']['warr'] = _u
    PRODUCTS[_k]['specs'].setdefault('warranty', (_t, 'warr', _n))

# Rule K exception (Caitlyn, Dec 31, 2026): a feature the maker's page never mentions is an assumed no.
# Never for the safety standard, "folds with the seats in" or a warranty: silence there doesn't mean no.
for _p in PRODUCTS.values():
    _s = next(k for k, u in _p['sources'].items() if u == _p['productUrl'])
    for _f in ('pushAndPull', 'seatsRecline', 'seatsRemovable', 'oneHandFold', 'selfStanding', 'takesCarSeat', 'takesBassinet', 'basketIncluded', 'cupHolder', 'snackTray', 'rainCover'):
        _p['specs'].setdefault(_f, (False, _s, "Not mentioned on the maker's page, so we're assuming no"))

# Gladly doesn't say, but buyers on its own page describe pushing and pulling, so no assumed no here.
for _k in ('gladly-family-anthem2', 'gladly-family-anthem4'):
    PRODUCTS[_k]['specs'].pop('pushAndPull')

# The same clip-on canopy fits both 4-seat Cruisers. Two can go on, one over each bench (Jan 1, 2027).
for _k in ('veer-cruiser-xl', 'veer-cruiser-city-xl'):
    PRODUCTS[_k]['sources']['can'] = 'https://www.rei.com/product/244319/veer-retractable-canopy-xl'
    PRODUCTS[_k]['addOns'] = PRODUCTS[_k].get('addOns', []) + [('Retractable Canopy XL', 69, 'can', '2027-01-01', 'For shade over one bench')]
