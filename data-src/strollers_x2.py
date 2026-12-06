CATEGORY = 'strollers'
TRIV = 'https://nunababy.com/usa/triv-next-stroller?color_ref=16693'
MIXX = 'https://www.nunababy.com/mixx'
TRVL = 'https://nunababy.com/usa/trvl-easy-fold-compact-stroller?color_ref=16708'
DEMI = 'https://nunababy.com/usa/strollers/demi-next-stroller'
EXTRA = {
 'nuna-triv-next': dict(
  sources=dict(nt=TRIV),
  specs=dict(ageRange=('Birth to 50 lb; PIPA car seat until about 6 months','nt'), recline=('3 positions, one hand','nt'), harness=('5-point no-rethread, converts to 3-point','nt'),
   canopy=('Extendable, UPF 50+, water-repellent, window, flip-out eyeshade','nt'), suspension=('All-wheel, plus spring under the seat','nt'),
   brakes=('One-touch rear brake','nt'), wheels=('Foam-filled rubber, swivel-lock front','nt'), foldType=('One hand; stands; folds flat either way the seat faces','nt'),
   reversibleSeat=(True,'nt'), materials=('All-season seat, Merino wool and TENCEL insert, leatherette pushbar; GREENGUARD Gold','nt'), includes=('Ring adapter for PIPA car seats','nt'))),
 'nuna-mixx-next': dict(productUrl=MIXX,
  sources=dict(nm=MIXX, bloomm='https://www.bloomingdales.com/shop/product/?ID=3946391', blmx='https://www.babylist.com/gp/nuna-mixx-next-stroller-with-mag-buckle/21607/731997', blmx2='https://babylist.com/gp/nuna-mixx-next-stroller-with-mag-buckle/21607/2072845', pbkm='https://www.potterybarnkids.com/products/nuna-mixx-next-stroller/?pkey=cnuna', blmx3='https://www.babylist.com/gp/nuna-mixx-next/21607/731997'),
  specs=dict(ageRange=('Birth to 50 lb','nm'), recline=('True-flat recline','blmx2'), reversibleSeat=(True,'nm'), harness=('Magnetic buckle, no-rethread','blmx'),
   canopy=('Extendable, UPF 50+, water-repellent, peekaboo window, eyeshade','blmx2'), brakes=('One-touch rear brake','blmx3'), foldType=('Compact fold-away axle; stands; trolley mode','blmx2'),
   bassinet=('Sold separately','nm'), materials=('Aluminum, plastic, polyester blend, rubber','bloomm'), warranty=('2 years','bloomm'),
   includes=('Ring adapter, canopy, arm bar, insert','pbkm')), drop=['reclinePositions']),
 'nuna-trvl': dict(productUrl=TRVL,
  sources=dict(ntv=TRVL, ntv0='https://nunababy.com/usa/trvl-easy-fold-compact-stroller?color_ref=16366', bloomt='https://bloomingdales.com/shop/product/nuna-trvl-stroller?ID=4258303', bltv='https://www.babylist.com/gp/nuna-trvl-easy-fold-compact-stroller-carry-bag/24317/1433822', bltv2='https://www.babylist.com/gp/nuna-nuna-x-babylist-trvl-easy-fold-compact-stroller-carry-bag/25731/1198577', bltv3='https://www.babylist.com/gp/nuna-trvl-easy-fold-compact-stroller-carry-bag/24317/1152292', pbkt='https://potterybarnkids.com/products/nuna-trvl-stroller', sgt='https://nunababy.com/sg/trvl-compact-travel-stroller'),
  specs=dict(ageRange=('Birth to 50 lb; PIPA car seat until baby sits unaided (about 6 months)','ntv0'), frontWheelIn=(6,'pbkt'), rearWheelIn=(6.75,'pbkt'),
   wheels=('EVA, quick-release; swivel-lock front','bloomt'), brakes=('One-touch rear brake','bltv3'), recline=('Multi-position, one hand; not fully flat','bltv'),
   harness=('Magnetic buckle, no-rethread','sgt'), foldType=('Self-folds at the push of a button; stands','bltv3'), oneHandFold=(True,'bloomt'),
   materials=('Polyester, plastic, aluminum, EVA wheels','bloomt'), warranty=('2 years','bloomt'), includes=('Canopy, carry bag','pbkt')),
  conflicts=[]),
 'nuna-demi-next': dict(productUrl=DEMI,
  sources=dict(nd=DEMI, nds='https://nunababy.com/sg/demi-next-stroller', bld='https://www.babylist.com/gp/nuna-demi-next-stroller/45001/2127169', bld2='https://www.babylist.com/gp/nuna-demi-next-stroller-1730394523/45001/2127169', albd='https://www.albeebaby.com/collections/facebook-promotions/products/nuna-demi-next-stroller-with-rider-board-caviar-chocolate'),
  specs=dict(ageRange=('Birth to 50 lb','pbk'), frontWheelIn=(8.5,'nds','Listed as 21.6 cm'), rearWheelIn=(12,'nds','Listed as 30.5 cm'), wheels=('Foam-filled','bld2'),
   suspension=('Custom dual suspension','bld2'), brakes=('One-touch rear brake','bld'), recline=('4 positions plus upright, one hand','bld'), reversibleSeat=(True,'bld'),
   harness=('Magnetic buckle, no-rethread','bld2'), canopy=('UPF 50+, water-repellent','nds'), selfStanding=(True,'bld2'),
   bassinet=('Sold separately','nd'), materials=('All-season seat, leatherette pushbar; GREENGUARD Gold','albd'),
   includes=('Rider board, rain cover, ring and post adapters','nd')),
  conflicts=[('unfoldedIn', [39.5, 24, 49], 'nd')]),
}
