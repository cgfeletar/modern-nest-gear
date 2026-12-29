"""Dec 29, 2026: limits from the makers' manuals, and manual links."""
CATEGORY = 'car-seats'
A1 = 'https://back.uppababy.com/media/b2/28/87/1745851420/1001-ARI-MANUAL_240304_US-EN-1.pdf?ts=1745851420'
A2 = 'https://back.prod.uppababy.com/media/2d/7f/0d/1760441697/US-EN_1002-ARI_AriaV2Manual_250904_(1).pdf'
RV = 'https://nunababy.com/media/catalog/product/N/u/Nuna_RAVA_UserManual_US_IM_001397A_a56b.pdf'
RP = 'https://nunababy.com/usa/rava-convertible-car-seat?color_ref=16366'
PO = 'https://manuals.plus/britax/poplar-car-seat-manual'
FL = 'https://www.manualslib.com/manual/864409/Clek-Fllo.html'
FO = 'https://support.clekinc.com/hc/article_attachments/360061905191/foonf_2016_Owners_Manual_US_EN.pdf/'
OLD = 'Poplars made before the 2025 update list a different range, so go by your label'
EXTRA = {
 'uppababy-aria': dict(manualUrl=A1, sources=dict(man=A1), specs=dict(rearFacingLb=([4, 30], 'man'), rearFacingMaxHeightIn=(30, 'man'), faaApproved=(True, 'man', 'Carrier only, without the base'))),
 'uppababy-aria-v2': dict(manualUrl=A2, sources=dict(man=A2), specs=dict(expirationYears=(7, 'man', 'From the date of manufacture'))),
 'nuna-rava': dict(manualUrl=RV, sources=dict(man=RV, pg=RP), specs=dict(widthIn=(19, 'pg'), dimsIn=([16, 19, 25], 'pg'), weightLb=(27.9, 'pg'),
  rearFacingMaxHeightIn=(49, 'man', 'From 18 in'), forwardFacingMaxHeightIn=(49, 'man', 'From 34 in'), faaApproved=(True, 'pg'))),
 'nuna-rava-next': dict(manualUrl='https://dl.nunababy.eu/Instruction_Manual/US/RAVA-next/Nuna_RAVAnext_UserManual_US.pdf'),
 'britax-poplar': dict(manualUrl=PO, sources=dict(man=PO), specs=dict(forwardFacingLb=([30, 65], 'man', OLD), forwardFacingMaxHeightIn=(49, 'man', 'From 35 in'))),
 'clek-fllo': dict(sources=dict(man=FL), specs=dict(rearFacingLb=([14, 50], 'man'), rearFacingMaxHeightIn=(43, 'man', 'Rear-facing from 25 in'))),
 'clek-foonf': dict(sources=dict(man=FO), specs=dict(faaApproved=(True, 'man'))),
 'graco-snugride-snugfit-35-dlx': dict(manualUrl='https://s7d9.scene7.com/is/content/NewellRubbermaid/DASH/S7_int/2020/NWL0001048258D_SnugFit_35_Elite_DLX_8BX02_8BX01_ENG[1].pdf'),
}
