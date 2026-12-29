"""Caitlyn, Dec 28, 2026: the maker's own numbers win on every product."""
CATEGORY = 'bassinets'
EXTRA = {
 # Maxi-Cosi gives depth, width and weight but no height, so the store sizes that disagreed are gone.
 'maxi-cosi-iora': dict(drop=['dimsIn'], dropConflicts=['weightLb'], sources=dict(m='https://consumercare.maxicosi.com/s/product/bt079fjcm/01t5G000006tKOkQAM?language=en_US'),
  specs=dict(footprintIn=([38.5, 26], 'm'), weightLb=(24, 'm'))),
}
