CATEGORY = 'strollers'
TV = 'https://nunababy.com/usa/tavotm-next'
TVRX = 'https://www.nunababy.com/usa/tavo-next-pipa-rx'
MI = 'https://cybex-online.com/en/us/p/10108412.html'
MICA = 'https://www.cybex-online.com/en/ca/p/10108412.html'
SP = 'https://www.thule.com/en-us/thule-spring-2'
PRODUCTS = {
 'nuna-tavo-next': dict(
  name='Nuna TAVO next', brand='Nuna', model='TAVO next', subtype='Full-size',
  summary="A mid-size Nuna that clicks straight onto PIPA car seats with no adapters. 23.2 lb before the insert, canopy and arm bar, with a 4-position recline.",
  productUrl=TV,
  retailers=[{'name':'Pottery Barn Kids','url':'https://potterybarnkids.com/products/nuna-tavo-next-stroller'},{'name':'Babylist','url':'https://www.babylist.com/gp/nuna-tavo-next-stroller-1730395458/21123/663921'}],
  sources=dict(tv=TV, tvrx=TVRX, tvts='https://nunababy.com/usa/all-products/tavo-next-pipa-urbn-travel-system', tvs='https://nunababy.com/usa/strollers/versatile-full-feature-strollers/tavo-next-stroller', bltv='https://www.babylist.com/gp/nuna-tavo-next-stroller-1730395458/21123/663919.md', pbktv='https://potterybarnkids.com/products/nuna-tavo-next-stroller'),
  specs=dict(weightLb=(23.2,'tvrx','Without insert, canopy and arm bar (about 3.2 lb more with them)'), seatLimitLb=(50,'tvrx'), ageRange=('Birth to 50 lb','tvrx'),
   foldedIn=([28.35,22.44,20.87],'tv'), unfoldedIn=([28.35,22.44,43.7],'tv'), basketLimitLb=(10,'bltv'),
   suspension=('Front and rear, plus Free-flex in the rear','tvts'), recline=('4 positions, one hand','tvrx'), harness=('Magnetic buckle','tvs'),
   canopy=('Oversized, extendable, UPF 50+, multiple windows','tvrx'), selfStanding=(True,'tvts'), oneHandFold=(True,'tvs'), foldType=('One hand; fold-away axle; trolley mode','tv'),
   carSeatCompat=('Nuna PIPA series, no adapters','tvs'), materials=('All-season seat that unsnaps to mesh; glossy black frame','tvts'), includes=('Infant insert, canopy, basket, arm bar','pbktv'))),
 'cybex-mios': dict(
  name='Cybex Mios', brand='Cybex', model='Mios', subtype='Compact',
  summary="Cybex's slim city stroller: 19.7 in wide and 21.4 lb, with a reversible seat and a 55 lb limit. Newborns ride in the Mios cot or a Cybex car seat.",
  productUrl=MI,
  retailers=[{'name':'Cybex','url':MI}],
  sources=dict(mi=MI, mica=MICA, mif='https://cybex-online.com/en/us/p/10108418.html', mica2='https://www.cybex-online.com/en/ca/p/10108418.html', miad='https://www.cybex-online.com/en/us/p/10108424.html', mius='https://www.cybex-online.com/en/us/p/10110508.html'),
  specs=dict(weightLb=(21.4,'mica'), seatLimitLb=(55,'mi'), ageRange=('6 months to about 4 years (55 lb); from birth with Mios cot or infant car seat','mius'),
   foldedIn=([16,19.7,30.1],'mica','Most compact fold'), unfoldedIn=([36.6,19.7,42.3],'mica'), recline=('Near-flat','mica2'), reversibleSeat=(True,'mica2'),
   harness=('One-pull','mica2'), canopy=('XXL, extendable','mica2'), bassinet=('Mios Fold Lux Carry Cot sold separately','mica2'),
   carSeatCompat=('Any CYBEX infant car seat, adapters included','miad'))),
 'thule-spring-2': dict(
  name='Thule Spring 2', brand='Thule', model='Spring 2', subtype='Compact',
  summary="A compact all-terrain stroller with no-flat foam tires and a 55 lb seat limit. The rear wheels tuck in when it folds, and it stands on its own.",
  productUrl=SP,
  retailers=[{'name':'Target','url':'https://www.target.com/p/thule-spring-2-0-compact-foldable-baby-lightweight-stroller-black/-/A-95175416'}],
  sources=dict(sp=SP, sphu='https://www.thule.com/en-hu/strollers/compact-strollers/thule-spring-2-_-11300252', spua='https://www.thule.com/en-ua/strollers/compact-strollers/thule-spring-2-_-11300252', spin='https://www.thule.com/en-in/strollers/compact-strollers/thule-spring-2-_-11300253', spvn='https://www.thule.com/en-vn/strollers/compact-strollers/thule-spring-2-_-11300260', spds='https://www.thule.com/en-us/strollers/compact-strollers/thule-spring-2-_-11300260', tgsp='https://www.target.com/p/product/-/A-94415298', tgsp2='https://www.target.com/p/product/-/A-95175416'),
  specs=dict(weightLb=(23.8,'sphu','Listed as 10.8 kg'), seatLimitLb=(55,'sp'), basketLimitLb=(22,'spvn','Listed as 10 kg'), foldedIn=([19.5,17.7,15.3],'sp'),
   unfoldedIn=([40.7,23.4,42.7],'tgsp','Length 35.2 to 40.7 in and height 38.6 to 42.7 in, depending on settings'),
   ageRange=('Birth with Thule bassinet or car seat adapters (sold separately); to 55 lb','tgsp2'), wheels=('Soft foam-filled, no-flat; 8.5 in','spin'),
   suspension=('Front wheel','spua'), harness=('5-point','sphu'), canopy=('Large, extendable, UPF 50+, rip-stop','spds'), oneHandFold=(True,'spua'), selfStanding=(True,'spua'),
   foldType=('One hand; rear wheels tuck in','spua'), bassinet=('Thule bassinet sold separately','tgsp2'), carSeatCompat=('With Thule Spring car seat adapters (sold separately)','tgsp2'))),
}
