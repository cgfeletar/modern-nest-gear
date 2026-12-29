"""Dec 29, 2026: Ergobaby Omni Classic, the Omni 360 under a new name (Caitlyn)."""
CATEGORY = 'carriers'
D = '2026-12-29'
P = 'https://ergobaby.com/en-us/products/omni-classic-baby-carrier'
M = 'https://ergobaby.com/cdn/shop/files/IM_Omni_Classic_ROW_251125_V1.pdf?v=628711123695269181'
B = 'https://www.babylist.com/gp/ergobaby-omni-classic-carrier/14243/2699242'
PRODUCTS = {
 'ergobaby-omni-classic': dict(
  name='Ergobaby Omni Classic', brand='Ergobaby', model='Omni Classic', subtype='Structured', lastChecked=D, recallChecked=D,
  summary="You may know it as the Omni 360. Same carrier, new name: four ways to carry, from 7 to 45 lb, with no newborn insert to buy.",
  productUrl=P, manualUrl=M, retailers=[{'name': 'Babylist', 'url': B}],
  sources=dict(pg=P, man=M, bl=B, size='https://help.ergobaby.com/hc/en-us/articles/47788794258587-What-is-the-weight-and-size-range-for-the-Omni-Classic-carrier',
   diff='https://ergobaby.com/en-us/blogs/tiny-adventures/ergobaby-carriers-whats-the-difference'),
  specs=dict(priceUsd=(179, 'pg', None, D), status=('Current', 'pg'), childWeightLb=([7, 45], 'man'), minHeightIn=(20, 'man'), ageRange=('0 to 48 months', 'pg'),
   newbornNoInsert=(True, 'diff'), waistIn=([26, 55], 'size'), seatAdjusts=(True, 'pg'), wearerSizes=('Petite to 4XL', 'pg'),
   carryPositions=(4, 'pg'), positions=('Front facing in, front facing out, back, hip', 'pg'),
   facingOut=(True, 'pg'), facingOutFrom=('At least 14 lb with strong head and neck control, around 5 months', 'man', 'Up to about 30 lb facing out'),
   hipCarry=(True, 'pg'), hipCarryFrom=('At least 17.2 lb, around 6 months', 'man'), backCarry=(True, 'pg'), backCarryFrom=('At least 17.2 lb, around 6 months', 'man'),
   fabric=('Mesh version 100% polyester; cotton version 100% cotton', 'pg'), meshPanel=(True, 'pg', 'Mesh version'), hipHealthy=(True, 'bl'),
   lumbarSupport=(True, 'pg'), hood=(True, 'pg', 'Sun and privacy hood'), machineWashable=(True, 'pg'), warranty=('ErgoPromise lifetime guarantee', 'pg'))),
}
