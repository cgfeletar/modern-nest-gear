"""Caitlyn, Dec 28, 2026: the maker's own numbers win on every product."""
CATEGORY = 'car-seats'
G = 'https://www.gracobaby.com/shop/car-seats/infant-car-seats/snugride-snugfit-35-dlx-infant-car-seat/SAP_2120493.html'
EXTRA = {
 'graco-snugride-snugfit-35-dlx': dict(sources=dict(m=G), dropConflicts=['rearFacingLb'],
  specs=dict(rearFacingLb=([4, 35], 'm'), rearFacingMaxHeightIn=(32, 'm', 'And head at least 1 in below the top of the seat'), expirationYears=(7, 'm', 'From the date of manufacture'))),
}
