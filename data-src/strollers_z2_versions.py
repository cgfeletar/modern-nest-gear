"""Latest and second-latest versions of popular strollers, added Dec 28, 2026, plus the prices found in the same pass.
Prices need a date (rule J). D = the page was seen today; other dates are the date of the stored copy we were shown."""
CATEGORY = 'strollers'
D = '2026-12-28'
BUG = 'https://www.bugaboo.com/us-en/'
NEW = BUG + 'new-arrivals/'
F5R = BUG + 'strollers/bugaboo-fox-5-renew/bugaboo-fox-5-renew-2-in-1-stroller-PM007634.html'
F5R2 = BUG + 'strollers/bugaboo-fox-5-renew/bugaboo-fox-5-renew-2-in-1-stroller-PM007564.html'
DFP = BUG + 'strollers/bugaboo-dragonfly-plus-seat/bugaboo-dragonfly-plus-seat-stroller-black-base-heritage-black-fabrics-misty-white-sun-canopy-PV008104.html'
BFP = BUG + 'strollers/bugaboo-butterfly-2-plus/bugaboo-butterfly-2-plus-travel-stroller-black-base-forest-green-fabrics-forest-green-sun-canopy-PV001794.html'
DK5 = BUG + 'strollers/bugaboo-donkey-5-mono/bugaboo-donkey-5-mono-bassinet-and-seat-stroller-PM007015.html'
MOCK = 'https://hellomockingbird.com/products/mockingbird-double-stroller-3'
MHELP = 'https://help.hellomockingbird.com/en_us/what-updates-have-happened-to-the-mockingbird-stroller-rJVjq9Vla.md'
YVER = 'https://support.stokke.com/hc/en-us/articles/45371116881041-Versions-compatibility-Stokke-YOYO'
YDIFF = 'https://www.stokke.com/GBR/en-gb/landing/yoyo3-vs-yoyo5-differences'
ALB_CRUZ = 'https://www.albeebaby.com/collections/uppababy-cruz-strollers'
REI_BOB = 'https://rei.com/b/bob-gear/c/strollers-and-accessories'
UB_V3 = 'https://www.macrobaby.com/blogs/newborn-baby-blogs/uppababy-vista-v3-stroller-guide'
CRUZ_PR = 'https://www.prnewswire.com/news-releases/uppababys-new-cruz-v3-just-dropped-and-its-kind-of-a-big-deal-302518794.html'
checked = dict(lastChecked=D, recallChecked=D)

PRODUCTS = {
 'bugaboo-fox-5-renew': dict(
  name='Bugaboo Fox 5 Renew', brand='Bugaboo', model='Fox 5 Renew', subtype='All-terrain', **checked,
  summary="The refreshed Fox 5: same folded and open size, with a reworked bassinet, a new mattress and more recycled fabric. The bassinet comes with it, and the handlebar goes from 36.2 to 42.5 in.",
  productUrl=F5R, retailers=[{'name': 'Bugaboo', 'url': F5R}], previousVersion='bugaboo-fox-5',
  sources=dict(b=F5R, b2=F5R2, bl='https://www.babylist.com/gp/bugaboo-fox-5-renew-complete-stroller-bassinet/71205/2365262'),
  specs=dict(priceUsd=(1499, 'b', 'With seat and bassinet', '2026-10-27'), status=('Current', 'b'), replaces=('Fox 5', 'b'),
   whatChanged=('Bassinet with a pocket on the apron and a quilted lining, new PureBreeze mattress, lower CO2 footprint', 'b'),
   weightLb=(26.45, 'b', 'Listed as 12.3 kg (26.45 lb)'), weightIncludes=('With the seat', 'b'),
   foldedIn=([17.3, 23.6, 35.4], 'b2', 'One piece. As two pieces: 35 × 20.9 × 13.4 in'), unfoldedIn=([36.6, 23.6, 41.3], 'b2'),
   handlebarMinIn=(36.2, 'b2'), handlebarMaxIn=(42.5, 'b2'), seatWidthIn=(15.4, 'b'), seatLimitLb=(50, 'b2'), basketLimitLb=(22, 'b2'), basketSize=('45 L', 'b2'),
   frontWheelIn=(8.5, 'b'), rearWheelIn=(12, 'b'), wheels=('Puncture-proof', 'b'), suspension=('Full suspension', 'b2'), harness=('5-point', 'b2'),
   recline=('Reclinable', 'b2'), reversibleSeat=(True, 'b2'), canopy=('Large, extendable, UPF 50+', 'b2'),
   oneHandFold=(True, 'b2'), selfStanding=(True, 'b2'), foldType=('One piece, self-standing, or two pieces for a flatter fold', 'b2'),
   ageRange=('Birth to about 4 years (50 lb)', 'b2'), flatForNewborn=('With the bassinet (included)', 'b2'), bassinet=('Included', 'b2'),
   carSeatCompat=('Yes, with adapters', 'b2'), bumperBar=(True, 'bl'),
   includes=('Seat, bassinet fabric, mattress, sun canopy, basket, car seat adapters', 'b'),
   materials=('100% recycled polyester outer fabric, vegan leather grips', 'b2'), warranty=('4 years when bought from Bugaboo', 'b'))),
 'bugaboo-dragonfly-plus': dict(
  name='Bugaboo Dragonfly Plus', brand='Bugaboo', model='Dragonfly Plus', subtype='Compact', **checked,
  summary="The newer Dragonfly: same 21.8 lb and same fold, with a longer seat and canopy. It folds with one hand with the seat on, and car seat adapters come in the box.",
  productUrl=DFP, previousVersion='bugaboo-dragonfly',
  retailers=[{'name': 'Bugaboo', 'url': DFP}, {'name': 'Babylist', 'url': 'https://www.babylist.com/gp/bugaboo-dragonfly-plus-seat-stroller/84627/3404354'}, {'name': 'Target', 'url': 'https://www.target.com/p/bugaboo-dragonfly-plus-easy-fold-full-size-stroller/-/A-1010762475'}],
  sources=dict(b=DFP, n=NEW, al='https://www.albeebaby.com/blogs/from-the-cradle/meet-the-bugaboo-dragonfly-plus'),
  specs=dict(priceUsd=(1099, 'b', 'Seat only. The set with a bassinet is $1,349', D), status=('Current', 'n'), replaces=('Dragonfly', 'al'),
   whatChanged=('Longer seat, longer canopy and visor, one-piece seat inlay, padded harness, seat-back pocket, new wheels and swivel lock', 'al'),
   weightLb=(21.8, 'b'), weightIncludes=('With the seat', 'b'), foldedIn=([14.2, 20.5, 35.4], 'b', 'One piece, with the seat'), unfoldedIn=([42, 20.5, 41], 'b'),
   handlebarMinIn=(39, 'b'), handlebarMaxIn=(41.3, 'b'), seatWidthIn=(11.8, 'b'), seatLimitLb=(50, 'b'), basketLimitLb=(22, 'b'),
   frontWheelIn=(7, 'b'), rearWheelIn=(8.5, 'b'), suspension=('Full suspension', 'b'), harness=('5-point', 'b'), recline=('Upright to flat, one hand', 'b'),
   reversibleSeat=(True, 'b'), canopy=('Extendable, UPF 50+, pop-out visor', 'b'), oneHandFold=(True, 'b'), selfStanding=(True, 'b'),
   foldType=('One hand, seat stays on', 'b'), ageRange=('Birth to 48 months with the seat', 'b'), bassinet=('Comes in the 2-in-1 set; holds up to 20 lb', 'b'),
   carSeatCompat=('Bugaboo Turtle Air Shield by Nuna, Clek Liing, Cybex Aton M and Aton 2, some Maxi-Cosi and Nuna; adapters included', 'b'),
   bumperBar=(True, 'b'), includes=('Seat, sun canopy, basket with rear bag, carry strap, bumper bar, car seat adapters', 'b'),
   materials=('100% polyester fabrics, vegan leather grips', 'b'), warranty=('2 years, plus 2 on the frame, seat frame and wheels if registered', 'b'))),
 'bugaboo-butterfly-2-plus': dict(
  name='Bugaboo Butterfly 2 Plus', brand='Bugaboo', model='Butterfly 2 Plus', subtype='Travel', **checked,
  summary="The Butterfly 2 with a seat that Bugaboo says reclines fully flat, a built-in newborn foot cover and a sturdier frame. Weight and folded size didn't change: 16 lb, 9.6 × 17.6 × 21.8 in.",
  productUrl=BFP, previousVersion='bugaboo-butterfly-2',
  retailers=[{'name': 'Bugaboo', 'url': BFP}, {'name': 'Babylist', 'url': 'https://www.babylist.com/gp/bugaboo-butterfly-2-plus-stroller/86187/3571870'}],
  sources=dict(b=BFP, n=NEW, mb='https://www.macrobaby.com/blogs/newborn-baby-blogs/bugaboo-butterfly-2-plus-vs-butterfly-2-what-actually-changed'),
  specs=dict(priceUsd=(579, 'n', '', D), status=('Current', 'n'), replaces=('Butterfly 2', 'mb'),
   whatChanged=('Fully flat recline, built-in newborn foot cover, padded headrest extension, sturdier chassis', 'b'),
   weightLb=(16, 'b'), weightIncludes=('Fully assembled', 'b'), foldedIn=([9.6, 17.6, 21.8], 'b', 'Listed as 17.6 × 9.6 × 21.8 in (width first)'),
   unfoldedIn=([37.2, 17.6, 40.5], 'b', 'Listed as 17.6 × 37.2 × 40.5 in (width first)'), handlebarMinIn=(40.3, 'b'), handlebarMaxIn=(40.3, 'b'),
   seatWidthIn=(11.8, 'b'), seatLimitLb=(50, 'b'), basketLimitLb=(17.6, 'b'), frontWheelIn=(5.5, 'b'), rearWheelIn=(6, 'b'), suspension=('Full suspension', 'b'),
   harness=('5-point', 'b'), recline=('Fully flat to upright', 'b'), canopy=('UPF 50+, peekaboo panel', 'b'), carryOn=(True, 'b', 'Bugaboo says check with your airline'),
   ageRange=('Birth to about 48 months', 'b'), flatForNewborn=('Yes, the seat reclines fully flat. Bugaboo recommends a car seat for newborn comfort', 'b'),
   carSeatCompat=('Bugaboo Turtle Air Shield by Nuna and others, with adapters (sold separately)', 'b'),
   includes=('Seat with footrest, sun canopy, underseat basket', 'b'), materials=('Polyester and polyamide fabrics', 'b'),
   warranty=('4 years from Bugaboo; 2 years elsewhere, doubled if registered', 'b'))),
 'mockingbird-single-to-double-3': dict(
  name='Mockingbird Single-to-Double 3.0', brand='Mockingbird', model='Single-to-Double 3.0', subtype='Single to double', **checked,
  summary="The 2026 update adds a built-in leg shade, a magnetic buckle and a canopy with two height settings. It's 28 lb with one seat, 36 lb with two, and the second seat is a $175 add-on.",
  productUrl=MOCK, previousVersion='mockingbird-single-to-double-2',
  retailers=[{'name': 'Mockingbird', 'url': MOCK}, {'name': 'Babylist', 'url': 'https://www.babylist.com/gp/mockingbird-single-to-double-stroller-3-0/77456/2715264'}, {'name': 'Target', 'url': 'https://www.target.com/p/mockingbird-modular-single-to-double-full-size-stroller-3-0/-/A-1009859885'}],
  sources=dict(m=MOCK, h=MHELP, t='https://www.target.com/p/mockingbird-modular-single-to-double-full-size-stroller-3-0/-/A-1009859885', bl='https://www.babylist.com/gp/mockingbird-single-to-double-stroller-3-0/77456/3991287.md'),
  specs=dict(priceUsd=(549, 'm', 'One seat', D), releasedYear=(2026, 'h', 'Mockingbird calls it new for 2026'), status=('Current', 'm'),
   whatChanged=('Built-in UPF 50+ leg shade, two canopy heights, reversible seat liner, magnetic buckle and longer straps, more pockets', 'h'),
   weightLb=(28, 'm', '36 lb with two seats'), weightIncludes=('One seat', 'm'), foldedIn=([34, 26, 18], 'm'), unfoldedIn=([33, 26, 40], 'm', 'Length is front to back wheel'),
   seatLimitLb=(50, 'm', '45 lb in each seat as a double'), childHeightMaxIn=(42, 'm'), basketLimitLb=(25, 'm'),
   frontWheelIn=(7, 't'), rearWheelIn=(9, 't'), wheels=('Never-flat', 'm'), suspension=('All-wheel', 'm'), harness=('Magnetic buckle, no-rethread', 'm'),
   recline=('5 positions', 'm'), reversibleSeat=(True, 'm'), canopy=('UPF 50+, two height settings', 'bl'), oneHandFold=(True, 'm'), selfStanding=(True, 'm'),
   foldType=('One hand; locks itself and stands', 'm'), convertsToDouble=(True, 'm', 'With the 2nd Seat Kit (sold separately)'),
   ageRange=('3 months to 50 lb (42 in); from birth with the infant insert, bassinet or car seat adapter', 'm'),
   flatForNewborn=('With the bassinet, infant insert or a car seat (sold separately)', 'm'), bassinet=('Sold separately', 'm'),
   carSeatCompat=('Most major infant car seats, with adapter (sold separately)', 'm'), bumperBar=(True, 'm', 'Mockingbird calls it a child bar'),
   includes=('Seat with canopy, leg shade, child bar', 'm'), warranty=('Lifetime', 'm')),
  addOns=[('2nd Seat Kit 3.0', 175, 'm', D, 'To seat a second child'), ('Bassinet', 160, 'm', D, 'One of the ways to use it from birth'), ('Car seat adapter', 50, 'm', D, 'To click in an infant car seat')]),
 'stokke-yoyo5': dict(
  name='Stokke YOYO5', brand='Stokke', model='YOYO5', subtype='Travel', **checked,
  summary="The YOYO with a new one-hand, one-motion fold and a leg rest built in. It's 15.4 lb and folds about an inch and a half thicker than the YOYO3, and it can't become a double.",
  productUrl=YDIFF, previousVersion='stokke-yoyo3',
  retailers=[{'name': 'Babylist', 'url': 'https://www.babylist.com/gp/stokke-yoyo5-stroller/88264'}],
  sources=dict(s=YDIFF, v=YVER, bl='https://www.babylist.com/gp/stokke-yoyo5-stroller/88264'),
  specs=dict(priceUsd=(549, 'bl', "Babylist's price", D), releasedYear=(2026, 'v', 'September 2026'), lineSinceYear=(2012, 'v', 'About 2012, as the Babyzen YOYO'), status=('Current', 'v'), replaces=('YOYO3', 'v'),
   whatChanged=('One-hand fold, redesigned and heavier frame, deeper recline, built-in leg rest, optional bumper bar; no longer makes a double', 's'),
   weightLb=(15.4, 's', 'Listed as 7 kg'), foldedIn=([20.5, 17.7, 8.7], 's', 'Listed as about 52 × 45 × 22 cm with the Seat Pack'), unfoldedIn=([41.7, 17.7, 31.9], 'bl'),
   seatLimitLb=(48.5, 'bl'), basketLimitLb=(22, 's', 'Listed as 10 kg'), suspension=('Four-wheel', 'bl'), recline=('Up to 149°', 's'),
   oneHandFold=(True, 's'), foldType=('One hand, one motion: slide, press and lift', 's'), convertsToDouble=(False, 's', 'Stokke sells it as a single only'),
   flatForNewborn=('With the Newborn Pack or bassinet, which both lie flat', 's'), bumperBar=(False, 's', 'Sold separately'), carSeatCompat=('Compatible with infant car seats', 'bl'), materials=('Machine-washable fabrics', 'bl'))),
 'uppababy-vista-v2': dict(
  name='UPPAbaby Vista V2', brand='UPPAbaby', model='Vista V2', subtype='Single to double', **checked,
  summary="The Vista before the V3. It's 27 lb with the seat, comes with a bassinet, and carries up to three kids with UPPAbaby's add-ons.",
  productUrl='https://support.uppababy.com/hc/en-ca/sections/360007020733-Vista-V2',
  retailers=[{'name': "Dillard's", 'url': 'https://www.dillards.com/p/vista-v2-convertible-standard-stroller/513444805'}],
  sources=dict(d='https://www.dillards.com/p/vista-v2-convertible-standard-stroller/513444805', mb=UB_V3),
  specs=dict(releasedYear=(2020, 'mb'), lineSinceYear=(2006, 'mb'), status=('Newer version out', 'mb', 'The Vista V3'),
   weightLb=(27, 'd'), weightIncludes=('Frame and seat', 'd'), foldedIn=([17.3, 25.7, 33.3], 'd', 'With the seat attached'), unfoldedIn=([36, 25.7, 39.5], 'd'),
   basketLimitLb=(30, 'd'), suspension=('All-wheel', 'd'), harness=('5-point, no-rethread', 'd'), recline=('Multi-position, one hand', 'd'),
   canopy=('Extendable, UPF 50+, zip-out fabric and mesh panels', 'd'), selfStanding=(True, 'd'), foldType=('One step; stands', 'd'),
   flatForNewborn=('With the bassinet (included)', 'd'), bassinet=('Included', 'd'), convertsToDouble=(True, 'd', 'With a RumbleSeat (sold separately)'),
   carSeatCompat=('UPPAbaby Mesa attaches without adapters', 'd'), bumperBar=(True, 'd'), rainCover=(True, 'd', 'Rain shield for the seat'),
   includes=('Seat with bumper bar, bassinet, bug shields, seat rain shield, bassinet storage bag', 'd'))),
 'uppababy-cruz-v2': dict(
  name='UPPAbaby Cruz V2', brand='UPPAbaby', model='Cruz V2', subtype='Full-size', **checked,
  summary="The Cruz before the V3. It's 25.5 lb and about 23 in wide, with a 30 lb basket and a fold that works with the seat on or off.",
  productUrl='https://support.uppababy.com/hc/en-us/sections/360006994394-Cruz-V2',
  retailers=[{'name': 'REI', 'url': 'https://www.rei.com/product/232279/uppababy-cruz-v2-stroller?sku=2322790002'}],
  sources=dict(r='https://www.rei.com/product/232279/uppababy-cruz-v2-stroller?sku=2322790002', pr=CRUZ_PR),
  specs=dict(priceUsd=(899.99, 'r', "REI's regular price", '2026-11-23'), status=('Newer version out', 'pr', 'The Cruz V3'),
   weightLb=(25.5, 'r', 'Listed as 25 lb 8 oz'), foldedIn=([16.5, 22.75, 33], 'r', 'Listed as 33 × 22.75 × 16.5 in, sides not labeled'), unfoldedIn=([37.5, 22.75, 40], 'r', 'Listed as 40 × 37.5 × 22.75 in, sides not labeled'),
   seatLimitLb=(50, 'r', 'Listed as overall weight capacity'), basketLimitLb=(30, 'r'), frontWheelIn=(7, 'r'), rearWheelIn=(10, 'r'), suspension=('Dual-action rear', 'r'),
   harness=('No-rethread', 'r'), recline=('Multi-position, one hand', 'r'), canopy=('Zip-out, UPF 50+', 'r'), selfStanding=(True, 'r'), foldType=('One step, seat on or off; stands', 'r'),
   carSeatCompat=('UPPAbaby Mesa attaches without adapters', 'r'), bumperBar=(True, 'r'), rainCover=(True, 'r', 'Rain shield'),
   includes=('Seat, bumper bar, rain shield, bug shield', 'r'))),
 'bugaboo-donkey-5': dict(
  name='Bugaboo Donkey 5', brand='Bugaboo', model='Donkey 5', subtype='Single to double', **checked,
  summary="The Donkey before the 6, shown here in its single (Mono) setup: 26.9 lb and 23.6 in wide, with a bassinet and a rain cover in the box.",
  productUrl=DK5, retailers=[{'name': 'Bugaboo', 'url': DK5}, {'name': 'Babylist', 'url': 'https://babylist.com/gp/bugaboo-donkey5-mono-complete-stroller/24778'}],
  sources=dict(b=DK5, six='https://www.bugaboo.com/be-en/bundles/donkey-5/', al='https://www.albeebaby.com/collections/example-colleciton-with-segments/products/bugaboo-donkey-5-mineral-mono-complete-single-to-double-stroller-black-washed-black'),
  specs=dict(priceUsd=(1729, 'b', 'Mono, with seat and bassinet', D), status=('Newer version out', 'six', 'The Donkey 6'),
   weightLb=(26.9, 'b', 'Mono setup'), foldedIn=([20.5, 23.6, 35.4], 'b', 'One piece. As two pieces: 35 × 23.6 × 13.8 in'), unfoldedIn=([33.5, 23.6, 43.7], 'b', 'Mono, handlebar at its lowest. 41.7 in long at its highest'),
   handlebarMinIn=(33.8, 'b'), handlebarMaxIn=(41.7, 'b'), seatLimitLb=(48.5, 'b', 'Per seat'), basketLimitLb=(22, 'b', 'Plus 22 lb in the side basket'),
   convertsToDouble=(True, 'al', 'Albee sells the Mono as a single-to-double'), frontWheelIn=(10, 'b'), rearWheelIn=(12, 'b'), canopy=('Peekaboo window', 'b'), selfStanding=(True, 'b'), foldType=('One piece, self-standing, or two pieces for a flatter fold', 'b'),
   ageRange=('Birth to 4 years', 'b'), flatForNewborn=('With the bassinet (included)', 'b'), bassinet=('Included', 'b'), rainCover=(True, 'b'),
   includes=('Bassinet and seat, mattress, sun canopy, rain cover, side basket, underseat basket', 'b'),
   materials=('100% polyester fabrics, faux leather grips', 'b'), warranty=('4 years when bought from Bugaboo', 'b'))),
}

EXTRA = {
 'mockingbird-single-to-double-2': dict(sources=dict(z_h=MHELP), specs=dict(status=('Newer version out', 'z_h', 'The 3.0'))),
 'stokke-yoyo3': dict(sources=dict(z_v=YVER, z_d=YDIFF),
  specs=dict(releasedYear=(2024, 'z_v', 'August 2024'), lineSinceYear=(2012, 'z_v', 'About 2012, as the Babyzen YOYO'), replaces=('YOYO2', 'z_v'), status=('Newer version out', 'z_v', 'The YOYO5'),
   whatChanged=('Basket limit doubled to 22 lb, ventilated seat and back, fourth shoulder strap height, reflective wheel rims, sold as Stokke instead of Babyzen', 'z_v'),
   recline=('Multi-position', 'z_d'), harness=('5-point', 'z_d'), foldType=('Two steps, one hand on the second', 'z_d'),
   convertsToDouble=(True, 'z_d', 'With YOYO connect (sold separately)'), bumperBar=(False, 'z_d', "Stokke doesn't make one for it"))),
 'uppababy-vista-v3': dict(previousVersion='uppababy-vista-v2'),
 'uppababy-cruz-v3': dict(previousVersion='uppababy-cruz-v2', sources=dict(z_alb=ALB_CRUZ),
  specs=dict(priceUsd=(899.99, 'z_alb', "Store's regular price", D), status=('Current', 'z_alb')),
  addOns=[('Bassinet V3', 279.99, 'z_alb', D), ('Snack tray', 59.99, 'z_alb', D), ('Car seat adapters (Maxi-Cosi, Nuna, Cybex, Clek)', 49.99, 'z_alb', D, 'To click in one of those infant car seats'), ('Car seat adapter (Chicco)', 49.99, 'z_alb', D, 'To click in a Chicco infant car seat')]),
 'uppababy-minu-v3': dict(sources=dict(z_tgt='https://www.target.com/p/-/A-95019207'), specs=dict(priceUsd=(499.99, 'z_tgt', "Target's price", D), status=('Current', 'z_tgt'))),
 'bugaboo-donkey-6': dict(previousVersion='bugaboo-donkey-5'),
 'nuna-mixx-next': dict(sources=dict(z_bl='https://www.babylist.com/gp/nuna-mixx-next/21607/2323349.md'), specs=dict(priceUsd=(900, 'z_bl', 'List price at Babylist', '2026-12-14'), status=('Current', 'z_bl'))),
 'nuna-demi-next': dict(sources=dict(z_dn='https://www.babylist.com/gp/nuna-demi-next-stroller-1730394523/45001/3571879', z_icon='https://www.blossom.baby/nuna-demi-icon-vs-nuna-demi-next'),
  specs=dict(priceUsd=(1000, 'z_dn', "Babylist's price", D), status=('Current', 'z_icon', 'The DEMI icon is a separate single stroller, not a replacement'), bumperBar=(True, 'z_dn'))),
 'bob-alterrain-pro': dict(sources=dict(z_rei=REI_BOB), specs=dict(priceUsd=(700, 'z_rei', "REI's price", D))),
 'bob-revolution-flex-3-duallie': dict(sources=dict(z_rei=REI_BOB), specs=dict(priceUsd=(800, 'z_rei', "REI's price", D)), addOns=[('Duallie snack tray', 55, 'z_rei', D)]),
 'thule-urban-glide-3': dict(sources=dict(z_rei='https://www.rei.com/product/C04571/thule-urban-glide-3-stroller'),
  specs=dict(unfoldedIn=([48.4, 27.2, 45.3], 'z_rei', "Listed as 48.4 × 45.3 × 27.2 in, sides not labeled; Thule gives 27.2 in as the doorway width"), frontWheelIn=(12, 'z_rei'))),
}
