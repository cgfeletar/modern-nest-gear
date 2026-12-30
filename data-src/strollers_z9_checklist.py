"""Dec 30, 2026: ready edits from docs/check-these.md. Brand pages and manuals take over from stores."""
CATEGORY = 'strollers'
JZ = 'https://www.joolz.com/us/en/strollers/440200-M.html'
MK_FAQ = 'https://hellomockingbird.com/pages/faq'
MK_MAN = 'https://air-original.imgix.net/760da96e-a763-4654-8f66-a14e76e8c159.pdf'
MK_NOTE = "Mockingbird's FAQ doesn't say which version"
BJ_CHART = 'https://s7d1.scene7.com/is/content/NewellBrands/bbj_stroller_ics_compatibility_chart_apr_2026pdf'
MODES = 'https://www.gracobaby.com/shop/strollers/full-size-strollers/modes-nest-stroller/SP_1961558.html'
EXTRA = {
 'joolz-aer2': dict(productUrl=JZ, sources=dict(jz=JZ), specs=dict(
  foldedIn=([20.87, 17.32, 9.06], 'jz', "Joolz's manual says 20.9 × 17.5 × 9.3"),
  unfoldedIn=([33.46, 17.72, 42.13], 'jz', "Joolz's manual says 33.5 × 17.5 × 41.9"),
  frontWheelIn=(5.7, 'jz'), rearWheelIn=(6.1, 'jz'),
  warranty=('2 years, or 10 years if registered within 6 months', 'jz'))),
 # The bundle pages these came from are gone. ageRange and weightIncludes still cite them.
 'mockingbird-single-to-double-2': dict(manualUrl=MK_MAN, sources=dict(faq=MK_FAQ, mkm=MK_MAN), specs=dict(
  weightLb=(27, 'faq', MK_NOTE), weightDoubleLb=(35, 'faq', MK_NOTE), foldedIn=([34, 25.5, 18], 'faq', MK_NOTE),
  basketLimitLb=(25, 'mkm'), seatLimitLb=(50, 'mkm', '45 lb in each seat as a double'), childHeightMaxIn=(42, 'mkm'),
  oneHandFold=(True, 'mkm'), reversibleSeat=(True, 'mkm'), selfStanding=(True, 'mkm'))),
 'baby-jogger-city-tour-2': dict(sources=dict(bjh='https://help.babyjogger.com/s/article/CITY-TOUR-2-SPECIFICATIONS'),
  specs=dict(foldedIn=([21.6, 16.9, 6.8], 'bjh'))),
 'baby-jogger-city-mini-gt2-double': dict(
  productUrl='https://www.babyjogger.com/strollers/shop-all-strollers/double-strollers/city-mini-gt2-double-stroller/SP_291459.html',
  sources=dict(chart=BJ_CHART), specs=dict(carSeatCompat=('Baby Jogger, Graco, Cybex, Maxi-Cosi and some Nuna PIPA seats, with adapters (sold separately)', 'chart',
   "Only with the canopy off. Baby Jogger's chart says no to Britax, Chicco, the original PIPA and the PIPA aire"))),
 'bugaboo-fox-5': dict(productUrl='https://www.bugaboo.com/us-en/strollers/bugaboo-fox-5/bugaboo-fox-5-2-in-1-stroller-PM006095.html'),
 'bugaboo-donkey-6': dict(specs=dict(
  foldedIn=([35.4, 24.2, 22], 'z_us', "One piece, with the seat. Bugaboo doesn't say which number is which"),
  unfoldedIn=([34.2, 23.6, 43.7], 'z_us', "Single mode with the seat. Bugaboo only labels the 23.6 in width, and says double mode is 5.5 in wider"))),
 'nuna-demi-next': dict(sources=dict(dn='https://nunababy.com/usa/demi-next-stroller'), specs=dict(
  unfoldedIn=([39.5, 24, 49], 'dn'),
  basketLimitLb=(20, 'man', "From an older manual. Nuna's product page says 22 lb and its current US manual says 30 lb"))),
 'graco-modes-nest': dict(sources=dict(gm=MODES),
  summary="A 22 lb full-size stroller whose seat flattens into a pramette, so no separate bassinet. The seat sits at three heights. Graco doesn't list a folded size.",
  specs=dict(weightLb=(21.96, 'gm'), unfoldedIn=([38.07, 26.77, 41.85], 'gm'))),
 'thule-shine': dict(sources=dict(news='https://www.thule.com/en-us/news/thule-shine-the-comfortable-and-compact-city-stroller'),
  specs=dict(basketLimitLb=(22, 'news', 'Listed as 10 kg'))),
 'bumbleride-indie-twin': dict(sources=dict(ad='https://bumbleride.com/products/indie-twin-car-seat-adapter-single-clek-maxi-cosi-cybex-nuna'),
  specs=dict(carSeatCompat=('Select Clek, Maxi-Cosi, Cybex and Nuna, with an adapter sold separately; fits two car seats', 'ad',
   "For Nuna, Bumbleride's adapter page lists the PIPA Lite models, the aire and the aire rx, not the PIPA or PIPA rx"))),
}
