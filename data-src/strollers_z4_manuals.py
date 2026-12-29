"""Dec 29, 2026: limits from the makers' manuals, manual links, and two-seat weights (project rule L)."""
CATEGORY = 'strollers'
UB = 'https://back.prod.uppababy.com/media/'
UV3 = 'https://uppababy.com/bundles/vista-configurations/vista-v3-toddler-seat-upper-adapters-and-rumbleseat-v3-bundle/'
NM = 'https://nunababy.com/media/catalog/product/N/u/Nuna_TRVL_UserManual_NA_IM_000291H_9334.pdf'
def man(url, **sp): return dict(manualUrl=url, sources=dict(man=url), specs=sp)
def merge(a, sources=None, specs=None, **kw):
    return {**a, 'sources': {**a['sources'], **(sources or {})}, 'specs': {**a['specs'], **(specs or {})}, **kw}
V2 = UB + '01/5e/3c/1746301567/VistaV2_Manual_230831.pdf'
C2 = UB + 'fe/b6/e3/1746301355/0420-CRZ_CruzV2Manual_090822.pdf'
C3 = 'https://back.uppababy.com/media/d4/ec/95/1755268188/NA_0403-CRZ_CruzV3Manual_250711_a11y.pdf'
M3 = UB + 'd6/b5/0a/1745851419/0803-MIN-NA-CN_MinuV3_Manual_250127.pdf'
R2 = UB + '6b/04/ab/1772548603/NA_1403-RDG-NA_RidgeV2Manual_251216.pdf'
DEMI = 'https://www.elfe.com/common/sitemedia/Demi%20Next%20EN_FR%20IM-00064E%20(North%20American)-19508814-1.pdf'
MIXX = 'https://usasupport.nunababy.com/hc/en-us/articles/12836208311311-MIXX-Next-FAQ'
JZ = 'https://joolz-pdf-manuals.s3.eu-central-1.amazonaws.com/Manuals+2025/Joolz+Aer2+-+Manual+-+Buggy+-+A5+-+INT+-+20260519+-+LR.pdf'
Y3 = 'https://www.stokke.com/on/demandware.static/-/Sites-stokke-master-catalog/default/dw47dc6afd/documents/inriverdocuments/1063380%20YOYO3%206%20PLUS%20user%20guide%20US%20-%20WEB.pdf'
SH = 'https://www.thule.com/-/s/approved/std.lang.all/67/38/1316738.pdf?rev=3.3'
MN = 'https://static.pcrichard.com/docs/2170910_Owners-Manual_01.pdf'
RG = 'https://manuals.plus/graco/ready2grow-series-stroller-manual'
KD = 'https://www.bugaboo.com/us-en/strollers/bugaboo-kangaroo/bugaboo-kangaroo-stroller-and-sibling-seat-bundle-PM008139.html'
EXTRA = {
 'uppababy-vista-v2': man(V2, seatLimitLb=(50, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(30, 'man'),
  ageRange=('3 months to 50 lb or 40 in; from birth with the bassinet or the Infant SnugSeat', 'man'),
  flatForNewborn=('With the bassinet, or the Infant SnugSeat (sold separately)', 'man', 'Bassinet to 20 lb, or until baby pushes up on hands and knees'),
  warranty=('2 years, plus 1 if you register within 3 months', 'man')),
 'uppababy-vista-v3': dict(sources=dict(pg='https://uppababy.com/strollers/full-size/vista-v3/', bn=UV3),
  specs=dict(weightLb=(27.6, 'pg', 'Frame and seat'), weightIncludes=('Frame and seat', 'pg'), seatLimitLb=(50, 'pg'), unfoldedIn=([36.5, 25.7, 39.5], 'bn'),
   flatForNewborn=('With the bassinet or the Infant SnugSeat (sold separately)', 'pg'))),
 'uppababy-cruz-v2': man(C2, seatLimitLb=(50, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(30, 'man'),
  ageRange=('3 months to 50 lb or 40 in; from birth with the Infant SnugSeat', 'man'), flatForNewborn=('With the Infant SnugSeat (sold separately)', 'man')),
 'uppababy-cruz-v3': man(C3, seatLimitLb=(50, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(30, 'man'),
  flatForNewborn=('Yes. From birth, with the seat fully reclined', 'man')),
 'uppababy-minu-v3': man(M3, seatLimitLb=(50, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(20, 'man'), flatForNewborn=('Yes. From birth, with the seat fully reclined', 'man')),
 'uppababy-ridge-v2': man(R2, seatLimitLb=(55, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(20, 'man'),
  flatForNewborn=('No. Seat from 3 months; from birth with the bassinet or an UPPAbaby infant car seat', 'man', 'UPPAbaby recommends waiting until 6 months to run or go off-road')),
 'nuna-mixx-next': dict(manualUrl='https://cdn.shopify.com/s/files/1/0136/6074/9882/files/Nuna_Mixx_Next_Assembly_Instructions.pdf',
  sources=dict(pg=MIXX, man='https://manualslib.mx/manual/902513/Nuna-Mixx-Next.html?page=3'),
  specs=dict(weightLb=(28.3, 'pg', 'Without arm bar and insert'), weightIncludes=('Not the arm bar or insert', 'pg'), seatLimitLb=(50, 'pg'), childHeightMaxIn=(45, 'man', "From a public copy of Nuna's manual"),
   flatForNewborn=('Yes. Nuna says from birth', 'pg'), foldedIn=([27.5, 23.5, 19], 'pg'), unfoldedIn=([32.7, 23.6, 45.3], 'pg'))),
 'nuna-demi-next': merge(man(DEMI, seatLimitLb=(50, 'man', 'Each seat'), childHeightMaxIn=(45, 'man'), basketLimitLb=(20, 'man')),
  sources=dict(sib='https://nunababy.com/usa/demi-next-trio-system-pipa-aire-rx-travel-system'),
  specs=dict(weightDoubleLb=(36, 'sib', 'The 26 lb stroller plus the 10 lb sibling seat. The 26 lb leaves out the canopy, insert and arm bar'))),
 'nuna-trvl': merge(man(NM, seatLimitLb=(50, 'man'), childHeightMaxIn=(45, 'man')),
  sources=dict(pg='https://nunababy.com/usa/trvl-easy-fold-compact-stroller', us='https://dl.nunababy.eu/Instruction_Manual/US/TRVL/Nuna_TRVL_UserManual_US.pdf'),
  specs=dict(basketLimitLb=(10, 'us'), weightLb=(13.6, 'pg', 'Without canopy and arm bar'), weightIncludes=('Not the canopy or arm bar', 'pg'),
   flatForNewborn=('No. Seat from when baby can sit up, around 6 months; from birth with a Nuna PIPA car seat', 'pg'))),
 'joolz-aer2': man(JZ, weightLb=(14.3, 'man'), seatLimitLb=(50, 'man'), basketLimitLb=(17, 'man', 'Listed as 8 kg / 17 lb'), ageRange=('Birth to 50 lb or 4 years, whichever comes first', 'man')),
 'stokke-yoyo3': man(Y3, seatLimitLb=(48.5, 'man'), childHeightMaxIn=(40, 'man'), basketLimitLb=(22, 'man')),
 'thule-shine': merge(man(SH, seatLimitLb=(49, 'man', 'Listed as 22 kg / 49 lb'), ageRange=('6 months, once baby sits unaided, to 49 lb; from birth with the Thule bassinet or another Thule newborn accessory', 'man'),
   flatForNewborn=('With the Thule bassinet or another Thule newborn accessory (sold separately)', 'man')),
  sources=dict(pg='https://www.thule.com/en-au/strollers/compact-strollers/thule-shine-_-11400202'),
  specs=dict(weightLb=(21.6, 'pg', 'Listed as 9.8 kg'), basketLimitLb=(22, 'pg', 'Listed as 10 kg'), foldedIn=([27.2, 20.5, 13.8], 'pg', 'Listed as 69 × 52 × 35 cm'))),
 'graco-modes-nest': man(MN, seatLimitLb=(50, 'man'), childHeightMaxIn=(45, 'man')),
 'graco-ready2grow-2': man(RG, seatLimitLb=(50, 'man', 'Front seat, bench and platform; the rear seat holds 40 lb'), childHeightMaxIn=(45, 'man', 'Front seat, bench and platform; 43 in for the rear seat')),
 'bugaboo-kangaroo': dict(sources=dict(two=KD), specs=dict(weightDoubleLb=(36.5, 'two'),
  ageRange=('Main seat from about 6 months to 4 years (50 lb); sibling seat from about 6 to 40 months (40 lb)', 'two'))),
 'bugaboo-donkey-6': dict(sources=dict(two='https://strolleria.com/blogs/news/bugaboo-donkey-6-new-product-comparison'),
  specs=dict(weightDoubleLb=(39.8, 'two', "Two seats. Bugaboo's own page lists 42.1 lb with a bassinet and a seat"))),
 'mockingbird-single-to-double-2': dict(sources=dict(two='https://hellomockingbird.com/products/double-stroller-bassinet-bundle-bloom'), specs=dict(weightDoubleLb=(35, 'two'), weightLb=(27, 'two'))),
 'mockingbird-single-to-double-3': dict(sources=dict(two='https://hellomockingbird.com/products/mockingbird-double-stroller-3'), specs=dict(weightDoubleLb=(36, 'two'), weightLb=(28, 'two'))),
}
