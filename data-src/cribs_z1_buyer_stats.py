"""Buyer stats added Dec 28, 2026. bigKidBed is "no" only when the maker lists what the crib converts to and leaves it out."""
CATEGORY = 'cribs'
EXTRA = {}
def put(slug, **k): EXTRA.setdefault(slug, dict(specs={}))['specs'].update(k)
KITS = {
 'babyletto-gelato-mini': 'All kits sold separately', 'babyletto-gelato': 'Toddler kit included; full-size kit sold separately',
 'babyletto-hudson': 'Toddler kit included', 'babyletto-lolly': 'Toddler kit included', 'babyletto-scoot': 'Toddler kit included',
 'babyletto-palma': 'Toddler kit included; full-size kit sold separately', 'bloom-alma-grow': 'Extension kit sold separately',
 'davinci-charlie-folding-mini': 'Twin kit sold separately', 'davinci-jenny-lind': 'Toddler kit sold separately',
 'davinci-kalani': 'Toddler and full-size kits sold separately', 'davinci-otto-mini': 'Toddler kit sold separately', 'davinci-otto': 'Toddler kit sold separately',
 'delta-children-essex': 'Daybed rail included; toddler guardrail sold separately', 'dream-on-me-aden-mini': 'Twin rails and bed frame sold separately',
 'graco-benton-drawer': 'Toddler guardrail and full-size kit sold separately', 'ikea-gulliver': 'Toddler kit included',
 'kalon-caravan': 'Toddler bed needs no kit; Divan kit sold separately', 'namesake-liberty': 'Toddler kit included',
 'oeuf-classic': 'Toddler kit sold separately', 'oeuf-sparrow': 'Toddler kit sold separately',
 'stokke-sleepi-bed': 'No kit needed; remove one side', 'ubabub-nifty-timber': 'Toddler kit sold separately',
}
for s, t in KITS.items(): put(s, conversionKits=(t, '@convertsTo'))
for s in ('babyletto-hudson babyletto-lolly babyletto-scoot bloom-alma-grow davinci-jenny-lind davinci-otto-mini davinci-otto delta-children-essex ikea-gulliver kalon-caravan '
          'namesake-liberty oeuf-classic oeuf-sparrow stokke-sleepi-bed ubabub-nifty-timber').split():
    put(s, bigKidBed=(False, '@convertsTo', 'Not one of the beds listed'))
put('kalon-caravan', lowestMattressIn=(7.5, '@mattressPositions'))

# Prices, warranties, limits and add-ons, researched Dec 28, 2026. asOf is the date on the copy of the page we read.
D = '2026-12-28'
NEED = "Every crib needs one; it's not included"
TODDLER = 'To turn it into a toddler bed'
FULL = 'To turn it into a full-size bed'
def src(slug, **k): EXTRA.setdefault(slug, dict(specs={})).setdefault('sources', {}).update(k)
def addons(slug, *a): EXTRA[slug]['addOns'] = list(a)

# Babyletto
BL = 'https://babyletto.com/'
BL_ALL = 'babyletto-gelato-mini babyletto-gelato babyletto-hudson babyletto-lolly babyletto-origami-mini babyletto-palma babyletto-scoot'.split()
for s in BL_ALL:
    src(s, z_col=BL + 'collections/cribs', z_war='https://support.babyletto.com/hc/en-us/articles/360057830774-What-is-your-warranty-policy',
        z_kit=BL + 'collections/conversion-kits', z_hud=BL + 'products/hudson-3-in-1-convertible-crib-with-toddler-bed-conversion-kit',
        z_lol=BL + 'products/lolly-3-in-1-convertible-crib-with-toddler-bed-conversion-kit')
    put(s, warranty=('1 year', 'z_war'), status=('Current', 'z_col'))
put('babyletto-hudson', priceUsd=(399, 'z_col', 'Up to $599, depending on the finish', D))
put('babyletto-lolly', priceUsd=(499, 'z_col', 'Store-exclusive finishes are $399', D))
put('babyletto-gelato', priceUsd=(399, 'z_col', 'Up to $499, depending on the finish', D))
put('babyletto-scoot', priceUsd=(399, 'z_col', 'Up to $499, depending on the finish', D))
put('babyletto-palma', priceUsd=(599, 'z_col', 'Up to $699, depending on the finish', D))
put('babyletto-origami-mini', priceUsd=(329, 'z_col', 'Up to $349, depending on the finish', D))
put('babyletto-gelato-mini', priceUsd=(329, 'z_col', 'Up to $349, depending on the finish', D))
AVO = 'babyletto x Avocado 2-stage crib mattress'
addons('babyletto-hudson', (AVO, 359, 'z_hud', D, NEED))
addons('babyletto-lolly', (AVO, 359, 'z_lol', D, NEED))
addons('babyletto-scoot', (AVO, 359, 'z_hud', D, NEED))
addons('babyletto-gelato', (AVO, 359, 'z_hud', D, NEED), ('Twin/full-size bed kit (M5789)', 129, 'z_kit', D, FULL))
addons('babyletto-palma', (AVO, 359, 'z_hud', D, NEED), ('Full-size bed kit (M7689)', 249, 'z_kit', D, FULL))
addons('babyletto-gelato-mini', ('Gelato Mini toddler bed kit', 99, 'z_kit', D, TODDLER))

# DaVinci
DV = 'https://davincibaby.com/'
for s in 'davinci-charlie-folding-mini davinci-jenny-lind davinci-kalani davinci-otto-mini davinci-otto'.split():
    src(s, z_col=DV + 'collections/cribs', z_kit=DV + 'collections/conversion-kits-accessories', z_war=DV + 'pages/warranty-policy',
        z_lim='https://support.davincibaby.com/hc/en-us/articles/360058807233-What-is-the-weight-limit-for-your-products',
        z_kal=DV + 'products/kalani-4-in-1-convertible-crib', z_otto=DV + 'products/otto-3-in-1-convertible-crib', z_char=DV + 'products/charlie-folding-portable-3-in-1-mini-crib')
    put(s, warranty=('1 year', 'z_war'), useLimit=('Child can climb out or reaches 35 in (89 cm)', 'z_lim'))
put('davinci-kalani', priceUsd=(299, 'z_kal', '', D), status=('Current', 'z_kal'))
put('davinci-jenny-lind', priceUsd=(249, 'z_col', 'Up to $279, depending on the finish', D), status=('Current', 'z_col'))
put('davinci-otto-mini', priceUsd=(279, 'z_col', '', D), status=('Current', 'z_col'))
put('davinci-otto', priceUsd=(299, 'z_otto', 'Honey and walnut are $349', D), status=('Current', 'z_otto'))
put('davinci-charlie-folding-mini', priceUsd=(229, 'z_char', '', '2026-12-17'), status=('Current', 'z_char'))
CM = 'DaVinci Comfort crib mattress'
addons('davinci-kalani', (CM, 99, 'z_kal', D, NEED), ('Toddler bed kit (M3099)', 89, 'z_kal', D, TODDLER), ('Twin/full-size bed kit (M4799)', 129, 'z_kal', D, FULL))
addons('davinci-jenny-lind', (CM, 99, 'z_kal', D, NEED), ('Jenny Lind toddler bed kit (M3199)', 89, 'z_kit', D, TODDLER))
addons('davinci-otto', (CM, 99, 'z_otto', D, NEED), ('Toddler bed kit (M12599)', 89, 'z_otto', D, TODDLER))
addons('davinci-otto-mini', ('Otto Mini toddler bed kit (M22599)', 89, 'z_kit', D, TODDLER))
addons('davinci-charlie-folding-mini', ('Twin/full-size bed kit (M5789)', 129, 'z_char', '2026-12-17', 'To turn it into a twin bed'))

# Oeuf
OE = 'https://oeufnyc.com/'
for s, price, kit, kitname in (('oeuf-sparrow', 1030, 295, 'Sparrow toddler bed kit'), ('oeuf-classic', 1120, 305, 'Classic toddler bed kit')):
    src(s, z_col=OE + 'collections/shop-all-crib-section', z_war=OE + 'pages/warranty', z_cl=OE + 'products/classic-crib')
    put(s, priceUsd=(price, 'z_col', '', D), warranty=('5 years, limited', 'z_war', 'On wood frames and wood components'))
    addons(s, ('Oeuf Dual Firm crib mattress', 325, 'z_col', D, NEED), (kitname, kit, 'z_col', D, TODDLER))
put('oeuf-sparrow', status=('Current', 'z_col'))
put('oeuf-classic', lineSinceYear=(2002, 'z_cl', "Oeuf's first design"))

# IKEA
src('ikea-gulliver', z_ik='https://www.ikea.com/us/en/p/gulliver-crib-white-80248525/')
put('ikea-gulliver', priceUsd=(299.99, 'z_ik', '', '2026-12-27'), status=('Current', 'z_ik'))
addons('ikea-gulliver', ('KRUMMELUR foam crib mattress', 99, 'z_ik', '2026-12-27', NEED))
src('ikea-sniglar', z_ik='https://www.ikea.com/us/en/p/gulliver-crib-white-50248541/')
put('ikea-sniglar', priceUsd=(129.99, 'z_ik', '', D), status=('Current', 'z_ik'), conversionKits=('Conversion kit included', 'z_ik'))
addons('ikea-sniglar', ('PELLEPLUTT foam crib mattress', 75, 'z_ik', D, NEED))

# Namesake
src('namesake-liberty', z_nm='https://namesakehome.com/products/liberty-3-in-1-convertible-spindle-crib-with-toddler-bed-conversion-kit')
put('namesake-liberty', priceUsd=(549, 'z_nm', '', D), status=('Current', 'z_nm'))

# Graco Benton (Storkcraft makes it) and Delta
src('graco-benton-drawer', z_sc='https://www.storkcraft.com/products/graco%C2%AE-benton-convertible-crib-with-drawer')
put('graco-benton-drawer', status=('Current', 'z_sc'), warranty=('1 year, limited', 'z_sc'), useLimit=('Child can easily climb out or reaches 35 in (89 cm)', 'z_sc'))
src('delta-children-essex', z_dl='https://www.deltachildren.com/products/essex-4-in-1-convertible-crib')
put('delta-children-essex', status=('Current', 'z_dl'))

# Stokke Sleepi V3
src('stokke-sleepi-bed', z_us='https://www.stokke.com/USA/en-us/nursery/stokke-sleepi/5916.html', z_mat='https://www.stokke.com/USA/en-us/nursery-accessories/baby-bed-accessories/6003.html',
    z_ver='https://support.stokke.com/hc/en-us/articles/45149520278801-Versions-compatibility-Stokke-Sleepi-Mini-Bed-Junior',
    z_alb='https://albeebaby.com/stokke-sleepi-bed-white.html', z_pbk='https://www.potterybarnkids.com/products/stokke-sleepi-crib/')
put('stokke-sleepi-bed', priceUsd=(849, 'z_us', '', D), status=('Current', 'z_us'), releasedYear=(2022, 'z_ver', 'September 2022'),
    lineSinceYear=(1995, 'z_ver', 'Stokke says about 1995'), replaces=('Sleepi V2', 'z_ver'),
    whatChanged=('Bed is 14 cm longer and lasts to 5 years instead of 3; the Junior extension is gone; V2 bed mattresses and extensions don\'t fit', 'z_ver'),
    wheels=(False, 'z_us', 'Sold separately; Stokke dropped them from the box in 2026'), mattressPositions=(4, 'z_alb'),
    warranty=('7 years', 'z_alb', "From Albee Baby's listing"), greenguardGold=(True, 'z_pbk'))
addons('stokke-sleepi-bed', ('Sleepi Bed mattress', 329, 'z_mat', D, NEED))
