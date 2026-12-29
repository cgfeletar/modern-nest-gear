"""Dec 29, 2026, second batch: limits from the makers' pages and manuals."""
CATEGORY = 'carriers'
MC = 'https://mobywrap.com/products/wrap-classic-black'
ME = 'https://mobywrap.com/products/moby-wrap-evolution-terracotta'
MES = 'https://stripeystork.org.uk/wp-content/uploads/2025/09/Moby-Wrap-Evolution.pdf'
WB = 'https://wildbird.co/blogs/news/baby-carrier-weight-limits'
WP = 'https://wildbird.co/products/sparrow-solid'
LB = 'https://www.manualslib.com/manual/2803410/Lille-Baby-Complete.html'
BB = 'https://manuals.plus/babybj-rn/baby-carrier-one-air-manual'
EXTRA = {
 'moby-classic-wrap': dict(sources=dict(m=MC), specs=dict(childWeightLb=([8, 33], 'm'), positions=('Front facing in, hip', 'm'), hipCarry=(True, 'm'),
  wearerSizes=('One size, petite to plus', 'm'), machineWashable=(True, 'm', 'Cold, gentle cycle'))),
 'moby-evolution-wrap': dict(sources=dict(m=ME, sheet=MES), specs=dict(childWeightLb=([8, 33], 'm', "The 33 lb is from Moby's US page. A Moby instruction sheet gives 8 to 30 lb, so go by the one that came with yours"),
  ageRange=('Newborn to 33 lb', 'm'), wearerSizes=('One size fits all', 'm'), fabric=('70% viscose, 30% cotton knit', 'm'), hipCarry=(True, 'sheet'))),
 'wildbird-ring-sling': dict(sources=dict(m=WB, pg=WP), summary="A 100% linen ring sling: on in seconds, folds into a diaper bag. Front or hip, 7 to 35 lb, standard or long.",
  specs=dict(childWeightLb=([7, 35], 'm'), wearerSizes=('Standard 74 in fits most; long 90 in for plus-size or 6 ft+', 'pg'))),
 'lillebaby-complete-all-seasons': dict(manualUrl=LB, sources=dict(man=LB, six='https://www.manualslib.com/manual/1578602/Lille-Baby-Complete.html'), specs=dict(positions=('Front fetal, front infant, front facing in, front facing out, hip, back', 'six'),
  facingOut=(True, 'man'), hipCarry=(True, 'man'), backCarry=(True, 'man'))),
 'babybjorn-one-air': dict(manualUrl=BB, sources=dict(man=BB), specs=dict(facingOutFrom=('5 months', 'man', 'Up to about 15 months and 26 lb (12 kg)'))),
}
