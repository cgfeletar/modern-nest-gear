"""Dec 30, 2026: Caitlyn's calls on links, versions and which number to show."""
CATEGORY = 'strollers'
D = '2026-12-30'
G1 = 'https://www.cybex-online.com/en/us/p/st-go-gazelle-s.html'
G2 = 'https://www.cybex-online.com/en/us/p/st-go-gazelle-s-3.html'
PRODUCTS = {
 'cybex-gazelle-s-2': dict(
  name='Cybex Gazelle S 2', brand='Cybex', model='Gazelle S 2', subtype='Single to double', lastChecked=D, recallChecked=D,
  summary="The newer Gazelle S, with lie-flat seats Cybex rates from birth and a fold that works with one or two seats on. It's 28.4 lb and 25.4 in wide, and the baskets hold up to 55 lb together.",
  productUrl=G2, previousVersion='cybex-gazelle-s', retailers=[{'name': 'Cybex', 'url': G2}], sources=dict(g2=G2),
  specs=dict(priceUsd=(999.95, 'g2', '', D), status=('Current', 'g2'), replaces=('Gazelle S', 'g2'),
   whatChanged=('Simpler fold, lie-flat seats from birth, improved suspension, a shopping basket that mounts high or low, 40+ setups', 'g2'),
   weightLb=(28.4, 'g2'), foldedIn=([12.6, 25.4, 29.3], 'g2'), unfoldedIn=([41.7, 25.4, 43.3], 'g2', 'The largest setting. Cybex lists 36.6 to 41.7 in long and 39.4 to 43.3 in high'),
   seatLimitLb=(50, 'g2', 'Each seat'), basketLimitLb=(55, 'g2', 'The shopping basket and the lower basket together'),
   ageRange=('Birth to about 4 years', 'g2'), flatForNewborn=('Lie-flat seat, from birth', 'g2'), recline=('Lie-flat', 'g2'),
   suspension=('Cushioned suspension', 'g2'), harness=('One-pull, adjusts with one hand', 'g2'), reversibleSeat=(True, 'g2'),
   canopy=('XXL, UPF 50+, mesh windows, three heights', 'g2'), bassinet=('Gazelle Fold Cot sold separately', 'g2'),
   carSeatCompat=('Car seat adapters included', 'g2', "Cybex's page doesn't name the seats they fit"), convertsToDouble=(True, 'g2'),
   foldType=('Folds with one or two seats attached', 'g2'), foldsWithBothSeats=(True, 'g2'),
   includes=('Frame with wheels, seat, shopping basket, stroller basket, bumper bar, canopy, rain cover, cup holder, car seat adapters', 'g2'),
   cupHolder=(True, 'g2'), rainCover=(True, 'g2'), bumperBar=(True, 'g2'))),
}
EXTRA = {
 # The Babylist and Pottery Barn Kids pages these came from are for the S 2, so they're off the original.
 'cybex-gazelle-s': dict(retailers=[], drop=['suspension', 'reversibleSeat', 'materials', 'wheels'], sources=dict(gone=G1, gz='https://www.cybex-online.com/en/us/p/10077350.html'),
  specs=dict(status=('Newer version out', 'gone', 'The Gazelle S 2'), basketLimitLb=(25, 'gz', 'Removable shopping basket. The lower basket holds another 30 lb'))),
 # Dead brand links, dropped. Mockingbird already shows the 3.0 as the newer version, and Bugaboo the Dragonfly Plus.
 'mockingbird-single-to-double-2': dict(productUrl=None),
 'baby-jogger-city-tour-2': dict(productUrl=None),
 'bugaboo-dragonfly': dict(productUrl=None),
 # Thule names no replacement.
 'thule-shine': dict(productUrl=None, retailers=[], sources=dict(disc='https://www.outdoorplay.com/products/thule-shine-stroller'), specs=dict(status=('Discontinued', 'disc'))),
 'joolz-aer2': dict(specs=dict(basketLimitLb=(17, 'man', "Listed as 8 kg / 17 lb. Joolz's US product page says 4 lb"))),
}
