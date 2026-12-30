"""Dec 30, 2026: Caitlyn's calls on versions, names and which number to show."""
CATEGORY = 'car-seats'
GTB = 'https://www.gracobaby.com/shop/car-seats/belt-positioning-booster-car-seats/turbobooster-2.0-highback-booster/SAP_2184597.html'
EXTRA = {
 # Replaced by the REVV maxx, which links back here with previousVersion.
 'nuna-revv': dict(retailers=[]),
 # Chicco's US site lists no NextFit anymore and names no replacement.
 'chicco-nextfit': dict(retailers=[], sources=dict(disc='https://kidsittingsafe.com/chicco-nextfit-reviews/'), specs=dict(status=('Discontinued', 'disc'))),
 'graco-snugride-snugfit-35-dlx': dict(name='Graco SnugRide SnugFit DLX', model='SnugRide SnugFit DLX',
  summary="Graco's popular infant seat: a 9.8 lb carrier, an anti-rebound bar on the base, and a click-in fit with Graco strollers. It used to be called the SnugFit 35 DLX."),
 'graco-turbobooster-2-0': dict(sources=dict(tb=GTB), specs=dict(dimsIn=([15, 16.73, 29.39], 'tb', 'Depth is what Graco calls car seat depth. It also lists a product depth of 9.09 in'))),
}
