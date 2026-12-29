"""Dec 29, 2026, second batch: limits and sizes from the makers' manuals and spec pages."""
CATEGORY = 'strollers'
T2 = 'https://help.babyjogger.com/s/article/CITY-TOUR-2-SPECIFICATIONS'
T2P = 'https://www.babyjogger.com/strollers/shop-all-strollers/compact-and-lightweight/city-tour-2-stroller/SAP_2081849.html'
T2M = 'https://manuals.plus/baby-jogger/city-tour-2-pushchair-manual'
G2M = 'https://s7d1.scene7.com/is/content/NewellBrands/nwl0001532613a-city-mini-gt2-double-usa-can-r07pdf'
G2P = 'https://www.babyjogger.com/strollers/shop-all-strollers/double-strollers/city-mini-gt2-double-stroller/SAP_2104205.html'
BOB = 'https://www.bobgear.com/adventure-guides-and-product-usage-tips/2024/9/25/choosing-the-perfect-bob-gear-jogging-stroller-a-guide-for-expecting-and-new-parents'
JP = 'https://www.joovy.com/products/zoom-360-ultralight-lightweight-performance-jogging-single-stroller-charcoal-1'
JM = 'https://manuals.plus/joovy/zoom360ul-single-jogging-stroller-manual'
TM = 'https://nunababy.com/media/catalog/product/N/u/Nuna_TRIVnext_UserManual_US_46b5.pdf'
TF = 'https://usasupport.nunababy.com/hc/en-us/articles/12836176806287-TRIV-next-FAQ'
GB = 'https://gb-online.com/en-us/strollers/pockit-all-city'
EXTRA = {
 'baby-jogger-city-tour-2': dict(manualUrl=T2M, dropConflicts=['flatForNewborn'], sources=dict(sp=T2, pg=T2P, man=T2M),
  summary="A 14.3 lb travel stroller that folds to carry-on size with one step. The seat limit is 45 lb, lower than most, and Baby Jogger says you can use it from birth.",
  specs=dict(weightLb=(14.3, 'sp'), unfoldedIn=([37.75, 19.6, 39.5], 'sp', "Length and handle height from Baby Jogger's spec sheet, width from its product page. The product page also lists 31.4 × 23.2 × 40.3 in without saying what that measures"),
   handlebarMinIn=(39.5, 'sp', 'Fixed height'), handlebarMaxIn=(39.5, 'sp', 'Fixed height'), seatWidthIn=(12, 'sp'), seatBackIn=(16.25, 'sp'), frontWheelIn=(5, 'sp'), rearWheelIn=(6, 'sp'),
   seatLimitLb=(45, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(15, 'man'), ageRange=('Birth to 45 lb', 'pg'),
   flatForNewborn=('Baby Jogger says from birth. The seat reclines to about 145°', 'pg'), recline=('Multiple positions, to about 145°', 'sp'))),
 'baby-jogger-city-mini-gt2-double': dict(manualUrl=G2M, sources=dict(man=G2M, pg=G2P),
  specs=dict(seatLimitLb=(50, 'man', 'Each seat'), childHeightMaxIn=(44, 'man'), basketLimitLb=(10, 'man', "Baby Jogger's product page says 15 lb. We show the lower number, from the manual"),
   ageRange=('Birth to 50 lb per seat', 'man'), unfoldedIn=([40.7, 29.25, 42.25], 'pg'), warranty=('Limited lifetime on the frame', 'pg'))),
 'bob-alterrain-pro': dict(sources=dict(pg=BOB), specs=dict(weightLb=(32.3, 'pg'), unfoldedIn=([46, 25.5, 45.5], 'pg'), selfStanding=(True, 'pg'), oneHandFold=(True, 'pg'),
   seatLimitLb=(75, 'pg', 'Child plus luggage. Anything in the basket or pockets counts toward the 75 lb'))),
 'joovy-zoom-360-ultralight': dict(manualUrl=JM, sources=dict(pg=JP, man=JM), specs=dict(weightLb=(25.7, 'pg', "Joovy's page also says 26.25 lb"), foldedIn=([34, 25, 19], 'pg'),
   unfoldedIn=([54, 25, 46], 'pg', 'Front wheel locked; 49 in long unlocked'), seatLimitLb=(75, 'pg'), childHeightMaxIn=(44, 'man'), basketLimitLb=(15, 'man'),
   ageRange=('3 months to 75 lb; from birth with a car seat adapter', 'pg'), flatForNewborn=('No. Seat from 3 months; from birth with a car seat adapter', 'pg'))),
 'nuna-triv-next': dict(manualUrl=TM, sources=dict(man=TM, faq=TF, pg='https://nunababy.com/usa/triv-next-stroller'),
  specs=dict(weightLb=(18.4, 'faq', 'Without insert, arm bar and canopy (about 2.6 lb more with them)'), weightIncludes=('Not the insert, canopy or arm bar', 'faq'),
   seatLimitLb=(50, 'man'), childHeightMaxIn=(45, 'man'), basketLimitLb=(10, 'man'), unfoldedIn=([33.5, 22.5, 42.25], 'pg', "Nuna's FAQ says 37 in long"))),
 'gb-pockit-plus-all-city': dict(sources=dict(pg=GB), specs=dict(seatLimitLb=(55, 'pg'), flatForNewborn=('No. Seat from 6 months', 'pg'))),
}
