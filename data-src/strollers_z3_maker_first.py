"""Caitlyn, Dec 28, 2026: the maker's own numbers win on every product. These replace store numbers the maker also publishes."""
CATEGORY = 'strollers'
KG = 'https://www.bugaboo.com/us-en/strollers/bugaboo-kangaroo/bugaboo-kangaroo-stroller-PM008140.html'
DK = 'https://www.bugaboo.com/us-en/strollers/bugaboo-donkey-6-single/bugaboo-donkey-6-2-in-1-stroller-PM007807.html'
EXTRA = {
 'bugaboo-kangaroo': dict(productUrl=KG, sources=dict(m=KG), dropConflicts=['weightLb'],
  summary="An inline single-to-double: the sibling seat goes in front rather than below. It weighs 28.77 lb fully assembled, and the basket holds 70 L.",
  specs=dict(weightLb=(28.77, 'm'), weightIncludes=('Fully assembled', 'm'), seatLimitLb=(50, 'm', 'Main seat; the sibling seat holds up to 40 lb'),
   foldedIn=([19.6, 24.4, 38.1], 'm', 'One piece. As two pieces: 36.22 × 20.87 × 14.17 in'), unfoldedIn=([39.3, 24.4, 44.49], 'm'),
   seatWidthIn=(12.2, 'm', 'Seat length 19.7 in'), handlebarMinIn=(38.9, 'm'), handlebarMaxIn=(42.5, 'm'), warranty=('4 years, extended', 'm'))),
 'bugaboo-donkey-6': dict(productUrl=DK, sources=dict(m=DK),
  specs=dict(weightLb=(33.7, 'm', 'With the seat; 35.9 lb with the bassinet'), weightIncludes=('With the seat', 'm'), seatLimitLb=(50, 'm', 'Per seat'), basketLimitLb=(33, 'm'),
   handlebarMinIn=(37.8, 'm'), handlebarMaxIn=(40.5, 'm'), frontWheelIn=(10, 'm'), rearWheelIn=(12, 'm'),
   warranty=('2 years, plus 2 on the chassis, seat frames, plastic seat parts and wheels if registered', 'm'))),
 # The US address for the Butterfly 2 now shows the Plus, so the maker link goes to the Butterfly 2's own page.
 'bugaboo-butterfly-2': dict(productUrl='https://www.bugaboo.com/es-en/strollers/bugaboo-butterfly-2/bugaboo-butterfly-2-travel-stroller-PM007649.html',
  sources=dict(m='https://bugaboo.com/us-en/strollers/bugaboo-butterfly'), specs=dict(warranty=('4 years, extended', 'm', 'Bugaboo says this covers all new strollers'))),
 'thule-urban-glide-3-double': dict(dropConflicts=['unfoldedIn'], conflicts=[('unfoldedIn', [48.8, 31.1, 44.5], 'z_nord')],
  specs=dict(unfoldedIn=([41, 31.5, 45.75], 'z_pbk', 'Thule itself gives only the width: 31.5 in'))),
 'bumbleride-indie-twin': dict(dropConflicts=['unfoldedIn'], specs=dict(unfoldedIn=([36, 29.5, 40], 'z_br'))),
 'stokke-yoyo3': dict(specs=dict(weightLb=(13.7, 'z_v', "Stokke lists 6.2 kg for the frame before the YOYO5"))),
 'mockingbird-single-to-double-2': dict(dropConflicts=['weightLb'], sources=dict(m='https://hellomockingbird.com/products/double-stroller-bassinet-bundle-bloom'),
  specs=dict(weightLb=(27, 'm', '35 lb with two seats'), weightIncludes=('Frame, one seat, wheels, canopy and basket', 'm'))),
 'baby-jogger-city-tour-2': dict(dropConflicts=['foldedIn'], sources=dict(m='https://babyjoggerstrollers.com.au/products/city-tour-2'),
  specs=dict(foldedIn=([23.4, 19.5, 7.5], 'm', 'Baby Jogger Australia lists H 59.5 × W 49.5 × D 19 cm'))),
}
