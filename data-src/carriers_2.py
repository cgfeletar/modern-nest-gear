CATEGORY = 'carriers'
PRODUCTS = {
 'tula-explore': dict(
  name='Tula Explore', brand='Tula', model='Explore', subtype='Structured',
  summary="Tula's do-more carrier: facing in, facing out and back carry, 7 to 45 lb with no insert, in cotton, linen or mesh.",
  productUrl='https://babytula.com/products/explore-baby-carrier-mesh-willow-grove-check',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/tula-explore-baby-carrier/87327/3669026'}],
  sources=dict(tx='https://babytula.com/products/explore-baby-carrier-mesh-willow-grove-check', bltx='https://www.babylist.com/gp/tula-linen-explore-carrier/37737/2561228', bltxh='https://www.babylist.com/gp/baby-tula-explore-carrier/37737/2190060'),
  specs=dict(childWeightLb=([7,45],'tx'), ageRange=('0 to 48 months','tx'), newbornNoInsert=(True,'tx'), waistIn=([27,57],'bltx'), wearerSizes=('Petite to 4XL','tx'),
   carryPositions=(3,'tx'), positions=('Front facing in, front facing out, back','tx','Facing out between 14 and 25 lb'), facingOut=(True,'tx'), backCarry=(True,'tx'),
   fabric=('Mesh version: 100% polyester main fabric and hood, mesh panel. Also sold in cotton and linen','tx'), meshPanel=(True,'tx','Mesh version'),
   hipHealthy=(True,'bltxh'), lumbarSupport=(True,'tx'), hood=(True,'tx'), pockets=('Phone pocket','tx'), machineWashable=(True,'tx','Cold'))),
 'tushbaby-hip-seat': dict(
  name='Tushbaby Hip Seat', brand='Tushbaby', model='Hip Seat Carrier', subtype='Hip seat',
  summary="A belt with a foam seat and lots of pockets, for the kid who wants up, then down, then up again. You still keep an arm around them.",
  productUrl='https://tushbaby.com/products/tushbaby',
  retailers=[{'name':'Target','url':'https://www.target.com/p/tushbaby-vegan-leather-hip-seat-baby-carrier-sand/-/A-84773143'},{'name':'Babylist','url':'https://www.babylist.com/gp/tushbaby-hip-seat-carrier/20377/3119280'}],
  sources=dict(tb='https://tushbaby.com/products/tushbaby', ttb='https://www.target.com/p/tushbaby-vegan-leather-hip-seat-baby-carrier-sand/-/A-84773143', bltb='https://www.babylist.com/gp/tushbaby-hip-seat/20377/475286.md'),
  specs=dict(childWeightLb=([8,45],'ttb','Tushbaby says up to 45 lb'), ageRange=('Newborn to 36 months','tb'), waistIn=([23,44],'tb','Extender adds up to 23 in'),
   carryPositions=(4,'tb'), positions=('Face to face, side, facing out','bltb'), hipCarry=(True,'tb'), backCarry=(False,'bltb'),
   fabric=('Fabric versions 100% polyester; vegan leather versions 100% polyurethane','tb'), size=('Seat 6 in long, 7.5 in wide','tb'),
   pockets=('Three or five storage pockets, depending on version','tb'), warranty=('1 year','tb'))),
 'wildbird-ring-sling': dict(
  name='WildBird Linen Ring Sling', brand='WildBird', model='Linen Ring Sling', subtype='Sling',
  summary="A 100% linen ring sling: on in seconds, folds into a diaper bag. Front or hip, 8 to 35 lb, standard or long.",
  productUrl='https://wildbird.co/collections/slings',
  retailers=[{'name':'Target','url':'https://www.target.com/p/-/A-80337064'},{'name':'Babylist','url':'https://www.babylist.com/gp/wildbird-linen-ring-sling/20387/1423027'}],
  sources=dict(wb='https://wildbird.co/', twb='https://www.target.com/p/-/A-80337064', twbw='https://www.target.com/p/wildbird-ring-sling-baby-carrier/-/A-81358386', blwb='https://www.babylist.com/gp/wildbird-linen-ring-sling/20387/1423027'),
  specs=dict(childWeightLb=([8,35],'twb'), ageRange=('0 to 36 months','wb'), wearerSizes=('Standard 74 in fits most; long 90 in for plus-size or 6 ft+','blwb'),
   positions=('Front and hip','wb'), hipCarry=(True,'wb'), facingOut=(False,'twb'), weightLb=(1,'twbw'),
   fabric=('100% linen','wb'), hipHealthy=(True,'twb'), machineWashable=(True,'twb','Air dry'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-06')
