"""Dec 29, 2026: Chicco KeyFit Max (Caitlyn). The ClearTex version, which is the base model."""
CATEGORY = 'car-seats'
D = '2026-12-29'
P = 'https://www.chiccousa.com/shop-our-products/car-seats/infant/keyfit-max-cleartex-infant-car-seat/87111.html'
M = 'https://www.chiccousa.com/on/demandware.static/-/Sites-chicco_catalog/default/dw5f004f1c/images/products/Manuals/car-seats/Chicco-KeyFit-Max-Infant-Car-Seat-Manual.pdf'
PRODUCTS = {
 'chicco-keyfit-max': dict(
  name='Chicco KeyFit Max', brand='Chicco', model='KeyFit Max', subtype='Infant', lastChecked=D, recallChecked=D,
  summary="The newest KeyFit: 4 to 30 lb and up to 32 in, with an anti-rebound bar and a headrest and harness that move up together. The carrier is 10 lb before you add a baby.",
  productUrl=P, manualUrl=M, retailers=[{'name': 'Babylist', 'url': 'https://www.babylist.com/gp/chicco-keyfit-max-cleartex-infant-car-seat/71751/2383558'}],
  sources=dict(pg=P, man=M, cs='https://carseat.org/wp-content/uploads/2025/07/Chicco-KeyFitMax-24ng.pdf'),
  specs=dict(priceUsd=(249.99, 'pg', 'ClearTex version; the Zip versions cost more', D), releasedYear=(2025, 'cs'), status=('Current', 'pg'),
   widthIn=(17, 'pg'), dimsIn=([28.75, 17, 24], 'pg'), carrierWeightLb=(10, 'pg'), baseWeightLb=(8.5, 'pg'),
   ageRange=('4 to 30 lb and up to 32 in', 'man'), rearFacingLb=([4, 30], 'man'), rearFacingMaxHeightIn=(32, 'man', 'And the head at least 1 in below the top of the headrest'),
   expirationYears=(6, 'man'), installMethods=('Base with SuperCinch LATCH or LockSure belt; carrier-only with a lap-shoulder belt', 'pg'), latch=(True, 'pg'),
   antiRebound=(True, 'pg'), baseIncluded=(True, 'pg'), installNoBase=(True, 'man'), faaApproved=(True, 'man', 'On forward-facing aircraft seats'),
   strollerCompat=('All Chicco strollers except the Liteway and Urbino', 'pg'), harnessPositions=(5, 'man'), noRethread=(True, 'pg', 'The harness moves with the headrest'),
   reclinePositions=(6, 'pg'), fmvss213a=(True, 'pg'), noAddedFr=(True, 'pg'), coverWashable=(True, 'man'),
   materials=('ClearTex fabric; GREENGUARD Gold certified', 'pg'))),
}
