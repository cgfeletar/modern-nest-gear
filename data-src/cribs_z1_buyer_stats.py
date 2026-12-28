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
