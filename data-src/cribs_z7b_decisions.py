"""Dec 30, 2026: Caitlyn's calls on the Sleepi Bed's limit and the Nifty Timber."""
CATEGORY = 'cribs'
EXTRA = {
 # Stokke's 264 lb reads like a limit for the bed, not the crib, so it's blank until Stokke says.
 'stokke-sleepi-bed': dict(drop=['weightLimitLb']),
 # Babyletto took the page down. Albee Baby still had the warm white on Dec 30.
 'ubabub-nifty-timber': dict(productUrl=None, retailers=[{'name': 'Albee Baby', 'url': 'https://www.albeebaby.com/products/ubabub-nifty-timber-3-in-1-crib-warm-white-finish'}],
  sources=dict(gone='https://www.babylist.com/gp/ubabub-nifty-timber-3-in-1-crib/15452/272990'),
  specs=dict(status=('Discontinued', 'gone', "Babylist says no longer available, and Babyletto took its page down. Some stores still have it"))),
}
