"""Caitlyn, Dec 28, 2026: the maker's own numbers win on every product."""
CATEGORY = 'carriers'
A = 'https://artipoppe.com/three-ergonomic-carry-positions/'
W = dict(sources=dict(m='https://help.ergobaby.com/hc/en-us/articles/47788756996635-What-Is-the-weight-and-size-range-for-the-Omni-Deluxe-Carrier'),
 specs=dict(waistIn=([26, 55], 'm', 'Ergobaby gives this range for all its carriers')))
EXTRA = {
 'artipoppe-zeitgeist': dict(drop=['hipCarry'], sources=dict(m=A, s='https://shop.artipoppe.com/us/zeitgeist-baby-carrier/1206-zeitgeist-baby-tweed-bw'),
  summary="The fancy one: jacquard and natural-fiber fabrics, 7 to 45 lb, newborn ready. Carries facing in, facing out or on your back, and one size fits every wearer.",
  specs=dict(positions=('Front facing in, front facing out, back', 'm'), carryPositions=(3, 'm'), facingOut=(True, 'm', 'With the insert that comes with it'), facingOutFrom=('6 months', 'm'),
   backCarry=(True, 'm'), backCarryFrom=('6 months', 's'))),
 **{s: W for s in ('ergobaby-omni-lite', 'ergobaby-aerloom', 'ergobaby-embrace', 'ergobaby-alta-hip-seat')},
}
