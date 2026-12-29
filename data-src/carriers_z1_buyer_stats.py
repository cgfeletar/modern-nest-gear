"""Buyer stats added Dec 28, 2026. A position is "no" only when the maker lists the ways to carry and leaves it out."""
CATEGORY = 'carriers'
EXTRA = {}
def put(slug, **k): EXTRA.setdefault(slug, dict(specs={}))['specs'].update(k)
NO = (False, '@positions', 'Not one of the positions listed')
for s in 'babybjorn-harmony cybex-coya ergobaby-aerloom infantino-flip-4-in-1 nuna-cudl-clik tula-explore tula-kid-carrier tula-original'.split(): put(s, hipCarry=NO)
for s in 'ergobaby-aura-wrap konny-flex'.split(): put(s, facingOut=NO, hipCarry=NO, backCarry=NO)
put('ergobaby-embrace', hipCarry=NO, backCarry=NO)
put('ergobaby-upsie-sling', facingOut=NO)
put('konny-dual-support-hip-seat', facingOut=NO, backCarry=NO)
put('moby-classic-wrap', backCarry=NO)
put('moby-evolution-wrap', facingOut=NO, backCarry=NO)
put('wildbird-ring-sling', backCarry=NO)
put('tushbaby-hip-seat', facingOut=(True, '@positions'))
put('cybex-coya', facingOutFrom=('About 4 to 6 months', '@positions'), backCarryFrom=('6 months', '@positions'))
put('ergobaby-aerloom', facingOutFrom=('Taller than 25 in', '@positions'), backCarryFrom=('Taller than 26 in and sitting unassisted', '@positions'))
put('ergobaby-omni-deluxe', facingOutFrom=('Taller than 25 in', '@positions'))
put('lillebaby-elevate', facingOutFrom=('6 months', '@positions'), hipCarryFrom=('6 months', '@positions'))
put('nuna-cudl-clik', facingOutFrom=('6 months and 20 lb, up to 30 lb', '@positions'), backCarryFrom=('9 months and 25 lb, up to 35 lb', '@positions'))
put('tula-explore', facingOutFrom=('14 lb, up to 25 lb', '@positions'))
put('tula-kid-carrier', backCarryFrom=('32 in tall', '@positions'))

# Prices, status, position minimums and the rest, looked up Dec 28, 2026.
D = '2026-12-28'
def more(slug, sources=None, addOns=None, **specs):
    put(slug, **specs)
    if sources: EXTRA[slug].setdefault('sources', {}).update(sources)
    if addOns: EXTRA[slug]['addOns'] = addOns

ERGO = dict(z_line='https://ergobaby.com/en-us/collections/baby-carriers', z_diff='https://ergobaby.com/en-us/blogs/tiny-adventures/ergobaby-carriers-whats-the-difference')
for _s, _p in {'ergobaby-omni-deluxe': 219, 'ergobaby-omni-lite': 139, 'ergobaby-embrace': 99, 'ergobaby-alta-hip-seat': 129, 'ergobaby-upsie-sling': 59, 'ergobaby-aura-wrap': 59}.items():
    more(_s, ERGO, priceUsd=(_p, 'z_line', '', D), status=('Current', 'z_line'))
SIT = 'Sitting up unassisted and at least 17.2 lb, usually around 6 months'
more('ergobaby-omni-deluxe', dict(z_od='https://ergobaby.com/en-us/products/omni-deluxe-baby-carrier?variant=51332180017440', z_bl='https://www.babylist.com/gp/-/22179/808722'),
 facingOutFrom=('Taller than 25 in with strong head and neck control, around 5 to 6 months', 'z_od', 'Ergobaby recommends 14 to 30 lb for facing out'),
 hipCarryFrom=(SIT, 'z_od'), backCarryFrom=(SIT, 'z_od'), newbornNoInsert=(True, 'z_diff'), lumbarSupport=(True, 'z_od'),
 seatAdjusts=(True, 'z_bl'), hipHealthy=(True, 'z_bl'))
more('ergobaby-aerloom', ERGO, newbornNoInsert=(True, 'z_diff'))
more('ergobaby-aura-wrap', fabric=('100% TENCEL Lyocell', 'z_diff'))

BJ = dict(z_mini='https://www.babybjorn.com/products/baby-carriers/baby-carrier-mini/?attribute_pa_color=sort&attribute_pa_material=cotton')
more('babybjorn-harmony', priceUsd=(249.99, 'bh', '', D), status=('Current', 'bh'), lumbarSupport=(True, 'bh', 'Padded back support'), warranty=('10 years', 'bh'),
 facingOutFrom=('Around 5 months, once neck muscles are strong enough', 'bh'), backCarryFrom=('1 year', 'bh'),
 addOns=[('Bib for Harmony', 19.99, 'bh', D), ('Cover', 49.99, 'bh', D), ('Winter cover', 99.99, 'bh', D)])
more('babybjorn-mini', BJ, priceUsd=(119.99, 'z_mini', '', D), status=('Current', 'z_mini'), warranty=('10 years', 'z_mini'), facingOutFrom=('5 months', 'z_mini'),
 addOns=[('Bibs for Mini, 2-pack', 19.99, 'z_mini', D), ('Cover', 49.99, 'z_mini', D), ('Winter cover', 99.99, 'z_mini', D)])

TULA = dict(z_all='https://babytula.com/collections/all')
more('tula-explore', TULA, priceUsd=(219, 'z_all', 'One print costs $239.99', D), status=('Current', 'z_all'))
more('tula-original', TULA, priceUsd=(179, 'z_all', '', D), status=('Current', 'z_all'))
more('tula-kid-carrier', TULA, priceUsd=(179, 'z_all', '', D), status=('Current', 'z_all'))

more('lillebaby-complete-all-seasons', dict(z_lc='https://www.lillebaby.com/products/lillebaby-complete-all-seasons-in-black'),
 priceUsd=(99.99, 'z_lc', 'Regular price', D), status=('Current', 'z_lc'), seatAdjusts=(True, 'z_lc'),
 waistIn=([24, 48], 'z_lc', 'LÍLLÉbaby also says the waistband extends to 52 in. An extender, sold separately, adds 9.5 in'),
 facingOutFrom=('6 months, with excellent head control', 'z_lc'), hipCarryFrom=('6 months, with strong, consistent head support', 'z_lc'),
 backCarryFrom=('Once baby fits the wide seat, about 18-month clothing size', 'z_lc'))
more('lillebaby-elevate', dict(z_le='https://www.lillebaby.com/products/elevate-6-in-1-baby-carrier-warm-sand'),
 priceUsd=(169.99, 'z_le', 'Regular price', D), status=('Current', 'z_le'), seatAdjusts=(True, 'z_le', 'Side panels zip up or down'),
 facingOutFrom=('6 months, with excellent head control', 'z_le'), hipCarryFrom=('6 months, with strong, consistent head support', 'z_le'))

more('nuna-cudl-clik', dict(z_line='https://nunababy.com/usa/cudl-baby-carrier-4in1', z_str='https://strolleria.com/blogs/news/nuna-cudl-vs-nuna-cudl-clik-baby-carrier-comparison'),
 priceUsd=(250, 'z_line', '', D), status=('Current', 'z_line'), releasedYear=(2022, 'z_str'), lineSinceYear=(2019, 'z_str', 'The first CUDL'),
 seatAdjusts=(True, 'z_str', 'Strap and button'), lumbarSupport=(True, 'z_str', 'Contoured lumbar padding'))

more('tushbaby-hip-seat', priceUsd=(75, 'tb', '', D), status=('Current', 'tb'), facingOutFrom=('6 months', 'tb'), hipCarryFrom=('4 months', 'tb', 'Listed as side carry'),
 addOns=[('Hands-free attachment', 65, 'tb', D, 'To carry without keeping an arm around baby'), ('Waistband extender', 5, 'tb', D, 'For waists over 44 in'), ('Crossbody strap', 12, 'tb', D)])

BOBA = dict(z_all='https://boba.com/collections/boba-baby-carriers')
more('boba-wrap', BOBA, priceUsd=(44.99, 'bw', 'Boba now calls it the Classic Baby Wrap', D), status=('Current', 'bw'), childWeightLb=([7, 35], 'bw', 'Boba says it works best up to 20 lb'))
more('boba-bliss', BOBA, priceUsd=(69.99, 'z_all', 'Organic Stone costs $79.99', D), status=('Current', 'z_all'))
more('solly-baby-wrap', dict(z_all='https://sollybaby.com/collections/wraps'), priceUsd=(74, 'z_all', 'Regular price for most solid colors; prints cost $84 to $88', D), status=('Current', 'z_all'))
MOBY = dict(z_all='https://mobywrap.com/collections/moby-baby-wrap-carriers')
more('moby-classic-wrap', MOBY, priceUsd=(45, 'z_all', 'Most solid colors; prints cost $50 to $55', D), status=('Current', 'z_all'))
more('moby-evolution-wrap', MOBY, priceUsd=(55, 'z_all', 'Regular price in the Hopscotch print', D))

# Minimum child height, plus weights and waists seen on the same pages.
HELP = 'https://help.ergobaby.com/hc/en-us/articles/'
more('babybjorn-harmony', minHeightIn=(21, '@childHeightIn'))
more('babybjorn-mini', minHeightIn=(21, '@childHeightIn'))
more('tula-kid-carrier', minHeightIn=(32, '@positions'))
more('ergobaby-omni-deluxe', dict(z_help=HELP + '47788756996635-What-Is-the-weight-and-size-range-for-the-Omni-Deluxe-Carrier'),
 minHeightIn=(20, 'z_help'), waistIn=([26, 55], 'z_help'))
more('ergobaby-aerloom', dict(z_ea='https://ergobaby.com/en-us/products/aerloom-baby-carrier?general_color=122&jumpTo=instructions_manuals'),
 minHeightIn=(20, 'z_ea', 'In newborn mode'), priceUsd=(249, 'z_ea', 'Regular price', D))
more('ergobaby-embrace', dict(z_w=HELP + '47788741955739-What-is-the-weight-of-the-Embrace-carrier', z_man='https://ergobaby.com/cdn/shop/files/Instructions_Manual_-_Embrace.pdf?v=11765452333681230108'),
 weightLb=(1.1, 'z_w', 'Listed as 17 oz (480 g) for the knit version'), facingOutFrom=('26 in tall and over 5 months, with strong head and neck control', 'z_man'))
more('ergobaby-alta-hip-seat', dict(z_man='https://ergobaby.com/cdn/shop/files/IM_ALTA_HIP_250305-V1.pdf?v=2719646922186698185'),
 facingOutFrom=('15 lb, about 5 months', 'z_man', 'With the removable panel on; 17 lb, about 6 months, on the hip seat alone'),
 backCarryFrom=('17 lb, about 6 months', 'z_man'))
more('cybex-coya', minHeightIn=(19.6, 'cc'), priceUsd=(299.95, 'cc', 'Regular price', D))
