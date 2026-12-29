"""Dec 29, 2026: when to stop using the Remi, from UPPAbaby's manuals."""
CATEGORY = 'bassinets'
R1 = 'https://back.prod.uppababy.com/media/06/b9/4a/1748279563/1601-REM-US_RemiManual_010424.pdf'
R2 = 'https://back.uppababy.com/media/5b/f3/0e/1788959538/NA_1602-REM_RemiV2manual_090126.pdf?ts=1788959538'
EXTRA = {
 'uppababy-remi': dict(manualUrl=R1, sources=dict(man=R1), specs=dict(useLimit=('Bassinet: baby begins to push up on hands and knees, or reaches 20 lb. Playard: child can climb out, or reaches 35 in', 'man'))),
 'uppababy-remi-v2': dict(manualUrl=R2, sources=dict(man=R2), specs=dict(useLimit=('Bassinet: baby begins to push up on hands and knees, or reaches 20 lb', 'man'))),
}
