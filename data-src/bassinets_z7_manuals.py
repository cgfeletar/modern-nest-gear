"""Dec 29, 2026: bassinet limits and specs checked against the makers' own US pages and manuals.
Cradlewise's 20 lb came from Wayfair; its manual says 18. The Snoozi's 33 lb is the overall limit: its US manual stops
the upper mattress position at 19.8 lb. The SNOO's FDA page now says 25 lb, so the 33 lb note is gone."""
CATEGORY = 'bassinets'
CW = 'https://assets.cradlewise.com/ebooks/user-manual-V11.pdf'
SZ = 'https://www.stokke.com/on/demandware.static/-/Sites-stokke-master-catalog/en_US/v1798528044299/documents/inriverdocuments/1062657_A%20Stokke%20Snoozi%20user%20guide%20USCA%20-%20WEB.pdf'
MS = 'https://images.salsify.com/image/upload/s--DiUovWzM--/sy3gzyhqqubhhl2acinw'
SN = 'https://cdn.shopify.com/s/files/1/1407/3324/files/SNOO_User_Guide.pdf'
SNP = 'https://www.happiestbaby.com/products/snoo-smart-bassinet'
H2 = 'https://cdn.shopify.com/s/files/1/0708/2259/2731/files/23442_Bassinest_2_in_1_Bedside_Owners_Manual_ENG_6_WEB_2.pdf'
EXTRA = {
 'cradlewise-smart-crib': dict(manualUrl=CW, sources=dict(man=CW), specs=dict(
  weightLimitLb=(18, 'man', 'Bassinet mode; crib mode to 33 lb'),
  useLimit=('Bassinet mode: baby begins to push up on hands and knees, or reaches 18 lb, whichever comes first', 'man', "Cradlewise's FAQ also says after about 5 months"))),
 'stokke-snoozi': dict(manualUrl=SZ, sources=dict(man=SZ),
  summary="A light oval bassinet on beech legs with breathable 3D mesh sides and two mattress heights. Stokke lists it to 33 lb and 9 months, but the upper height stops at 19.8 lb or when baby pushes up on hands and knees.",
  specs=dict(
  weightLimitLb=(33, 'sz', 'Listed as 15 kg / 33 lbs. Upper mattress position: 19.8 lb'),
  useLimit=('Upper position: baby begins to push up on hands and knees, or reaches 19.8 lb. Lower position: child can climb out, or reaches 35 in', 'man'),
  heightPositions=(2, 'sz', 'Two mattress heights'))),
 'maxi-cosi-starling': dict(manualUrl=MS, sources=dict(man=MS), specs=dict(
  useLimit=('Baby begins to push up on hands and knees, or reaches 20 lb, whichever comes first', 'man'))),
 # z_sn is the product page; the old address redirects here.
 'snoo-smart-sleeper': dict(manualUrl=SN, productUrl=SNP, sources=dict(man=SN, z_sn=SNP), specs=dict(
  weightLimitLb=(25, 'man'), meshSides=(True, 'sf'), mattressIncluded=(True, 'sf'),
  includes=('3 organic cotton SNOO Sleep Sacks (S, M, L), mattress, water-resistant cover, organic cotton sheet, 4 legs, cable guide, power supply', 'sf'))),
 'halo-2-in-1-bedside-sleeper': dict(manualUrl=H2, sources=dict(man=H2), specs=dict(
  bedHeightMaxIn=(24.5, 'man', 'Bedside mode; and at least 19.7 in'))),
}
