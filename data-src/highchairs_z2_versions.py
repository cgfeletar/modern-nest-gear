"""Older and newer versions of popular high chairs, added Dec 28, 2026."""
CATEGORY = 'high-chairs'
D = '2026-12-28'
PRODUCTS = {
 'lalo-the-chair-ii': dict(
  name='Lalo The Chair II 7-in-1 High Chair', brand='Lalo', model='The Chair II (7-in-1 High Chair)', subtype='Convertible',
  summary="Lalo's newer chair: 14 lb, eight footrest heights, and booster adaptors and play chair legs in the box. Rated to 30 lb as a high chair, 50 lb as a booster and 250 lb as a play chair.",
  productUrl='https://www.meetlalo.com/products/the-chair-ii', retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/lalo-7-in-1-high-chair/82209/3191116'}],
  sources=dict(l2='https://www.meetlalo.com/products/the-chair-ii', bl='https://www.babylist.com/gp/lalo-7-in-1-high-chair/82209/3191116', cb='https://www.crateandbarrel.com/lalo-the-chair-ii-7-in-1-baby-coconut-white-high-chair/s661156'),
  specs=dict(priceUsd=(249.99,'l2',None,D), status=('Current','l2'), footprintIn=([24,20,33.6],'bl','Listed as 20 in L × 24 in W × 33.6 in H'), weightLb=(14,'l2'),
   weightLimitLb=(30,'l2','High chair mode; 50 lb as a booster'), chairLimitLb=(250,'l2','As a play chair'), ageRange=('From about 4 to 6 months, when the child can sit up unaided','l2'),
   footrestAdjusts=(True,'bl'), footrestRange=('8 heights','bl'), harnessPoints=(5,'bl','Magnetic buckle'), strapMaterial=('Silicone','l2','Wipe clean with a damp cloth and mild soap'),
   trayIncluded=(True,'bl'), trayDishwasher=(True,'cb'), cushionIncluded=(False,'bl','Not in the box list; the seat cushion is sold on its own'),
   includes=('Chair, backrest with 5-point harness, tray, booster adaptors and play chair legs','bl'), soldSeparately=('Seat cushion and rocker','l2'),
   convertsToToddler=(True,'bl'), convertsTo=('Booster seat, child chair, play chair and play stool','bl'), material=('Beechwood, BPA-free plastic and silicone straps','l2')),
  addOns=[('The Chair II Cushion',39.99,'l2',D), ('Rocker',149.99,'l2',D)]),
}
for _v in PRODUCTS.values():
    _v['recallChecked'] = D
    _v['lastChecked'] = D
EXTRA = {
 'lalo-the-chair-ii': dict(previousVersion='lalo-the-chair'),
}
