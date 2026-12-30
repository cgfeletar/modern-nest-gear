"""Dec 29, 2026: high chairs checked against the makers' own US pages and manuals."""
CATEGORY = 'high-chairs'
D = '2026-12-29'
STK = 'https://www.stokke.com/on/demandware.static/-/Sites-stokke-master-catalog/en_US/v1798528044299/documents/inriverdocuments/1064645_B%20Tripp%20Trapp%20Baby%20Set%202%20user%20guide%20-%20USCA%20-%20WEB.pdf'
CHI = 'https://www.chiccousa.com/on/demandware.static/-/Sites-chicco_catalog/default/dw77666f81/images/products/Manuals/highchairs/Chicco-Polly-Highchair-Manual.pdf'
JOO = 'https://www.joovy.com/products/nook-highchair-compact-fold-swing-open-tray-black-1'
EXTRA = {
 'stokke-tripp-trapp': dict(lastChecked=D, manualUrl=STK, sources=dict(mn=STK), specs=dict(
  chairLimitLb=(300, 'mn', 'Without the Baby Set'),
  ageRange=('6 to 50 months with the Baby Set; from birth with the Newborn Set, sold separately', 'tt', "Stokke's US manual says until 36 months, or when the child can get in and out safely on their own"))),
 'ikea-antilop': dict(lastChecked=D),
 # Strolleria's ZAAZ link now lands on its homepage.
 'nuna-zaaz': dict(lastChecked=D, manualUrl='https://dl.nunababy.eu/Instruction_Manual/US/ZAAZ/Nuna_ZAAZ_UserManual_US.pdf',
  retailers=[{'name': 'Pottery Barn Kids', 'url': 'https://potterybarnkids.com/products/nuna-zaaz-high-chair/?pkey=cnuna'}]),
 'lalo-the-chair': dict(lastChecked=D, manualUrl='https://cdn.shopify.com/s/files/1/0037/5062/5344/files/The_Chair_Manual.pdf',
  # Lalo's old product page and the Pottery Barn Kids bundle page are both gone, so the material comes from the live store page.
  sources=dict(wl='https://help.meetlalo.com/article/v3ssawux23-weight-limit', ag='https://help.meetlalo.com/article/xb770knpap-what-age-is-the-chair-designed-for', pbk='https://potterybarnkids.com/products/lalo-the-chair'),
  specs=dict(weightLimitLb=(30, 'wl', "Lalo's manual says 33 lb; its help center says 30"),
   ageRange=('From about 4 to 6 months', 'ag', "Lalo's manual says to wait until the child can sit up unaided. We found no upper age from Lalo; Babylist says up to 3 years"),
   material=('ABS plastic seat; FSC-certified beechwood legs', 'pbk'))),
 'bugaboo-giraffe-complete': dict(lastChecked=D, sources=dict(tr='https://www.bugaboo.com/us-en/high-chair/accessories/bugaboo-giraffe-tray-black-200003002.html'), specs=dict(
  footprintIn=([21.1, 23.2, 30.1], 'bg', 'The chair on its own, listed as 23.2 × 21.1 × 30.1 in (L × W × H). 33.5 in high with the baby set, and 25.2 in long with the tray'),
  weightLb=(11, 'bg', 'Bugaboo also gives 11 lb for the chair sold on its own. It lists the baby set (1.59 lb) and tray (1.19 lb) separately'),
  trayDishwasher=(True, 'tr', 'Up to 149°F'))),
 'joovy-nook': dict(lastChecked=D, productUrl=JOO, manualUrl='https://cdn.shopify.com/s/files/1/0738/3387/3636/files/16_5_2-Nook-New-Trilingual-Manual.pdf', sources=dict(jn=JOO), specs=dict(
  ageRange=('From 6 months, up to 50 lb', 'jn', "Joovy's manual says up to 4 years"))),
 'graco-blossom-6-in-1': dict(lastChecked=D, manualUrl='https://s7d2.scene7.com/is/content/Newellsync/116846', specs=dict(
  chairLimitLb=(60, 'gb', 'As a toddler booster. The manual gives the same limit for the youth chair'),
  ageRange=('Up to 6 years', 'gb', "Graco's manual says up to 3 years as a high chair"))),
 'chicco-polly': dict(lastChecked=D, manualUrl=CHI, sources=dict(mn=CHI), specs=dict(
  footprintIn=([21.5, 33, 41], 'cp', "From Chicco's size diagram: 21.5 in across the front, 33 in along the side, 41 in tall"),
  trayDishwasher=(True, 'mn', 'The tray insert. The main tray wipes clean'))),
 'skip-hop-eon': dict(lastChecked=D, manualUrl='https://cdn.bfldr.com/7AQFZOE0/at/63rffc5fsmfmnv886mt7mh2b/9M494410-04_EON_4-in-1_High_Chair_INS_US-CAN_Web_011624.pdf'),
 'ingenuity-smartclean-trio-elite': dict(lastChecked=D, specs=dict(ageRange=('6 to 60 months', 'ig'))),
}
