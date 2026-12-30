"""Dec 30, 2026: ready edits from docs/check-these.md. Brand pages and manuals take over from stores."""
CATEGORY = 'carriers'
LL = 'https://www.lillebaby.com/products/lillebaby-complete-all-seasons-in-black'
KT = 'https://babyktan.com/products/baby-ktan-original-baby-wrap-carrier-infant-and-child-sling-simple-wrap-holder-for-babywearing-no-rings-or-buckles-carry-newborn-up-to-35-lbs'
SO = 'https://sollybaby.com/products/wrap-carrier-black'
WB = 'https://wildbird.co/products/sparrow-ring-sling'
TULA = 'https://help.babytula.com/hc/en-us/articles/53063813071515-What-are-the-measurements-of-all-of-your-products'
EXTRA = {
 'lillebaby-complete-all-seasons': dict(productUrl=LL, sources=dict(ll=LL, faq='https://www.lillebaby.com/pages/faq-contact'), specs=dict(
  positions=('Front fetal, front infant, front facing in, front facing out, hip, back', 'll'), carryPositions=(6, 'll'),
  lumbarSupport=(True, 'll'), hood=(True, 'll', 'Removable'), hipHealthy=(True, 'll'),
  newbornNoInsert=(True, 'faq', 'From 7 lb. The fetal position needs an infant pillow, sold separately'),
  fabric=('Cotton-poly blend', 'll', "LÍLLÉbaby's collection page says 100% cotton"))),
 'baby-ktan-original': dict(productUrl=KT, sources=dict(kt=KT), specs=dict(
  childWeightLb=([8, 35], 'kt'), carryPositions=(5, 'kt'), fabric=('Cotton with one-way stretch', 'kt'))),
 'solly-baby-wrap': dict(productUrl=SO,
  summary="A thin, stretchy TENCEL Modal wrap for the early months, 8 to 25 lb. Lighter and cooler than most wraps.",
  sources=dict(so=SO, wm='https://cdn.shopify.com/s/files/1/0218/6894/files/The_Wrap_Manual.pdf'), specs=dict(
  ageRange=('0 to 6 months', 'so', "Solly's blog says you can keep wrapping up to 25 lb"),
  size=('About 5.5 yards long, 24 to 26 in wide', 'so', 'Solly gives the length. The width is from Babylist'),
  positions=('Front facing in, upright', 'wm'), carryPositions=(1, 'wm'), hipCarry=(False, 'wm', 'Not one of the positions listed'))),
 'artipoppe-zeitgeist': dict(productUrl='https://shop.artipoppe.com/us/947-zeitgeist-denim'),
 'wildbird-ring-sling': dict(productUrl=WB, sources=dict(ws=WB), specs=dict(
  hipHealthy=(True, 'ws'), wearerSizes=('Standard 74 in fits most; long 90 in for plus-size or 6 ft+', 'ws'),
  backCarry=(False, 'ws', "The product page says front or hip. WildBird's slings collection page also says back"))),
 'ergobaby-omni-lite': dict(
  summary="Ergo's simple one: facing in only, 7 to 35 lb, no insert needed, in mesh, cotton or linen. Fewer buckles to figure out at 3 a.m.",
  specs=dict(fabric=('100% polyester mesh, 100% cotton, or 55% linen and 45% cotton', 'ol'), meshPanel=(True, 'ol', 'The mesh version; it also comes in cotton and linen'))),
 'babybjorn-mini': dict(specs=dict(childWeightLb=([7, 24], 'bm', "BabyBjörn's US manual says 25 lb"))),
 'babybjorn-harmony': dict(specs=dict(childHeightIn=([21, 39], 'bh', "BabyBjörn's US manual says 40 in"),
  facingOutFrom=('Around 5 months, once neck muscles are strong enough', 'bh', "Up to 26 lb facing out, per BabyBjörn's US manual"))),
 'tula-original': dict(sources=dict(ms=TULA), specs=dict(weightLb=(1.7, 'ms'), waistIn=([27, 57], 'ms', 'Belt with its extra webbing'))),
 'tula-explore': dict(sources=dict(ms=TULA, ihdi='https://help.babytula.com/hc/en-us/articles/53063802297243-Is-the-Explore-Carrier-acknowledged-as-hip-healthy-by-the-International-Hip-Dysplasia-Institute-IHDI'),
  specs=dict(weightLb=(1.7, 'ms'), waistIn=([27, 57], 'ms', 'Belt with its extra webbing'), hipHealthy=(True, 'ihdi'))),
 'moby-classic-wrap': dict(sources=dict(mw='https://mobywrap.com/collections/moby-baby-wrap-carriers'), specs=dict(
  childWeightLb=([8, 33], 'm', "Moby's manual says 35 lb"), hipHealthy=(True, 'mw'))),
 'tushbaby-hip-seat': dict(specs=dict(childWeightLb=([8, 45], 'tb'), carryPositions=(4, 'tb'),
  positions=('Feeding, face to face, side, facing out', 'tb'), facingOut=(True, 'tb'),
  facingOutFrom=('6 months', 'tb', 'Another answer on the same page says around 4 to 6 months'))),
}
