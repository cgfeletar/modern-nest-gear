"""Dec 29, 2026, second batch: limits from the makers' manuals."""
CATEGORY = 'car-seats'
D = 'https://www.doona.com/en-us/parenting-tips/myths-vs-facts-what-you-need-to-know-about-car-seat-safety'
TB = 'https://carseat.org/wp-content/uploads/2024/10/Graco-TurboBooster2.0-23ng.pdf'
KF = 'https://www.chiccousa.com/on/demandware.static/-/Sites-Chicco-Library/default/dwe548f772/manuals/car-seats/chicco-kidfit-plus-booster-car-seat-manual-2022.pdf'
HP = 'https://csus.britax.com/media/13022367/new-p10237400a_user-guide-highpoint-midpoint-us_web.pdf'
EXP = dict(sources=dict(exp=D), specs=dict(expirationYears=(6, 'exp', 'From the date of manufacture')))
EXTRA = {
 'doona-x': EXP,
 # Doona's US page says 30 lb; its US user guides (2021 and 2023) say 35. Lower number shown (project rule A).
 'doona-plus': dict(sources=dict(exp=D, pg='https://www.doona.com/en-us/car-seat-stroller/collections/doona-slate-green'),
  specs=dict(expirationYears=(6, 'exp', 'From the date of manufacture'), rearFacingLb=([4, 30], 'pg', "From Doona's US page. Some Doona user guides say 35 lb, so go by the label on your seat"))),
 'graco-turbobooster-2-0': dict(manualUrl=TB, sources=dict(man=TB), specs=dict(boosterMaxHeightIn=(57, 'man', 'From 43 in, with or without the back'),
  ageRange=('At least 4 years; 43 to 57 in', 'man'), expirationYears=(10, 'man', 'From the date of manufacture'))),
 'britax-highpoint': dict(sources=dict(man=HP), specs=dict(faaApproved=(False, 'man', "Not certified for aircraft: planes don't have shoulder belts"))),
 'chicco-kidfit-cleartex-plus': dict(manualUrl=KF, sources=dict(man=KF, tech='https://carseat.org/wp-content/uploads/2025/12/Chicco-KidfitPlus-22ng.pdf'),
  specs=dict(ageRange=('At least 4 years; 44 to 57 in', 'man'), expirationYears=(8, 'tech', 'From the date of manufacture'))),
}
