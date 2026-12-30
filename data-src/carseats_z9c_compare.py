"""Dec 30, 2026: found while writing the comparison pages."""
CATEGORY = 'car-seats'
PRX = 'https://www.nunababy.com/pipa-rx'
PRX_MAN = 'https://nunababy.com/media/catalog/product/N/u/Nuna_PIPArx_UserManual_US_a434.pdf'
EXTRA = {
 # Nuna's page and one US manual say 4 to 30 lb and 30 in; another US manual says 32 and 32. The lower one shows.
 'nuna-pipa-rx': dict(manualUrl=PRX_MAN, sources=dict(prx=PRX, prxm=PRX_MAN), specs=dict(
  rearFacingLb=([4, 30], 'prx', "One of Nuna's US manuals says 32 lb, so go by the label on your seat"),
  rearFacingMaxHeightIn=(30, 'prx', "From 16 in. One of Nuna's US manuals says 32 in, so go by the label on your seat"),
  ageRange=('4 to 30 lb and 16 to 30 in', 'prx'),
  noRethread=(False, 'prxm', 'You move the straps to a different slot'))),
}
