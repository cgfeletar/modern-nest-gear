"""Dec 29, 2026, last batch: limits and positions from the makers."""
CATEGORY = 'carriers'
SO = 'https://sollybaby.com/pages/faq'
SP = 'https://sollybaby.com/products/wrap-duo'
TU = 'https://tushbaby.com/pages/baby'
TM = 'https://manuals.plus/tushbaby/b07pj8h7tq-baby-and-toddler-hip-seat-carrier-manual'
BB = 'https://www.manualslib.com/manual/1533316/Babybjorn-Baby-Carrier-One.html?page=9'
EXTRA = {
 'solly-baby-wrap': dict(sources=dict(faq=SO, pg=SP), specs=dict(childWeightLb=([8, 25], 'faq'), facingOut=(False, 'faq'), backCarry=(False, 'faq'),
  wearerSizes=('One size, XXS to XXL+', 'pg'), hipHealthy=(True, 'pg'))),
 # Tushbaby says older kids can ride piggyback, so the store's "no" to back carry is gone.
 'tushbaby-hip-seat': dict(drop=['backCarry'], sources=dict(m=TU, man=TM), specs=dict(childWeightLb=([8, 45], 'm'), carryPositions=(4, 'm'),
  positions=('Feeding, face to face, side, facing out', 'man'), facingOut=(True, 'man'))),
 'babybjorn-one-air': dict(sources=dict(lim=BB), specs=dict(childWeightLb=([8, 33], 'lim', "From BabyBjörn's Baby Carrier One manual, which covers the One Air"))),
}
