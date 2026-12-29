"""Earlier versions of popular cribs, added Dec 28, 2026."""
CATEGORY = 'cribs'
_V = 'https://support.stokke.com/hc/en-us/articles/45149520278801-Versions-compatibility-Stokke-Sleepi-Mini-Bed-Junior'
PRODUCTS = {
 'stokke-sleepi-v2': dict(
  name='Stokke Sleepi Bed V2', brand='Stokke', model='Sleepi Bed (V2)', subtype='Convertible',
  summary="The shorter oval Sleepi, sold until August 2022. It runs to 3 years as a bed, or up to 10 with the Junior kit. V3 bed mattresses don't fit it.",
  productUrl=_V, retailers=[], lastChecked='2026-12-28', recallChecked='2026-12-28',
  recall='resolved', recallUrl='https://www.cpsc.gov/Recalls/2007/CPSC-Stokke-Announce-Recall-of-Sleepi-Crib-Foam-Mattresses-Due-to-Entrapment-Hazard',
  recallNote='In August 2007, Stokke recalled about 1,000 foam mattresses sold with oval Sleepi cribs from September 2006 to March 2007 (entrapment hazard). Model numbers: 660321, 660320, 660301, 660305, 660318, 652268, 652269, 652246, 652247 and 652248. The number is on the packaging and the underside of the crib.',
  sources=dict(ver=_V, alb='https://www.albeebaby.com/stokke-sleepi-crib-white.html'),
  specs=dict(status=('Discontinued', 'alb'), releasedYear=(2003, 'ver', 'Stokke says about 2003; sold until August 2022'), lineSinceYear=(1995, 'ver', 'Stokke says about 1995'),
   replaces=('Sleepi V1', 'ver'), whatChanged=('More air holes in the plywood base, new brackets, and a Junior bed with a higher weight limit', 'ver'),
   footprintIn=([50, 29, 34], 'alb'), weightLb=(43.7, 'alb'),
   mattressSize=('Stokke Sleepi Bed Mattress V2', 'ver', "The V3 bed mattress doesn't fit"),
   convertsTo=('Junior bed, up to 10 years (Junior kit sold separately)', 'alb'), conversionKits=('Junior kit sold separately', 'alb'),
   wheels=(True, 'alb', 'Lockable swivel wheels'), material=('Solid beech wood', 'alb'))),
}
EXTRA = {'stokke-sleepi-bed': dict(previousVersion='stokke-sleepi-v2')}
