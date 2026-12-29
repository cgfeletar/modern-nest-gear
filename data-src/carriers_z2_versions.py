"""Second-latest versions of popular carriers, added Dec 28, 2026. The newer product points back with previousVersion."""
CATEGORY = 'carriers'
D = '2026-12-28'
PRODUCTS = {
 'babybjorn-one-air': dict(
  name='BabyBjörn One Air', brand='BabyBjörn', model='Baby Carrier One Air', subtype='Structured',
  summary="The mesh carrier that came before Harmony: 8 to 33 lb, birth to 3 years, facing in, facing out or on your back. BabyBjörn has discontinued it.",
  productUrl='https://www.babybjorn.com/baby-carrier-one-air/',
  retailers=[],
  sources=dict(oa='https://www.babybjorn.com/baby-carrier-one-air/', aloa='https://www.albeebaby.com/products/babybjorn-baby-carrier-one-air-3d-mesh-navy-blue'),
  recallNote="BabyBjörn's own carrier recalls covered the Original (1999) and the Active (2004), not the One Air.",
  lastChecked=D, recallChecked=D,
  specs=dict(priceUsd=(219.99, 'oa', 'Last list price. BabyBjörn shows every color out of stock', D),
   status=('Discontinued', 'oa', 'BabyBjörn recommends Harmony instead'),
   childWeightLb=([8, 33], 'aloa'), ageRange=('0 to 3 years', 'oa'),
   positions=('Facing in, facing out, back', 'oa'), facingOut=(True, 'oa'), facingOutFrom=('5 months', 'aloa'),
   hipCarry=(False, '@positions', 'Not one of the positions listed'), backCarry=(True, 'oa'),
   fabric=('3D mesh and lining, both 100% polyester', 'oa'), meshPanel=(True, 'oa'), hipHealthy=(True, 'oa'),
   machineWashable=(True, 'oa', 'Warm, 104°F; do not tumble dry'), warranty=('10 years', 'oa'))),
}
EXTRA = {
 'babybjorn-harmony': dict(previousVersion='babybjorn-one-air',
  sources=dict(z_oa='https://www.babybjorn.com/baby-carrier-one-air/'),
  specs=dict(replaces=('Baby Carrier One Air', 'z_oa', 'BabyBjörn discontinued the One Air and recommends Harmony'))),
}
