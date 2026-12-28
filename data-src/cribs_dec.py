CATEGORY = 'cribs'
PRODUCTS = {
 'ikea-gulliver': dict(
  name='IKEA GULLIVER Crib', brand='IKEA', model='GULLIVER Crib, white (802.485.25)', subtype='Standard',
  summary="IKEA's solid wood crib with the toddler conversion kit already in the box. Two base heights, a standard 27 1/2 × 52 in mattress and a 50 lb max load.",
  productUrl='https://www.ikea.com/us/en/p/gulliver-crib-white-80248525/',
  retailers=[{'name':'IKEA','url':'https://www.ikea.com/us/en/p/gulliver-crib-white-80248525/'}],
  sources=dict(ig='https://www.ikea.com/us/en/p/gulliver-crib-white-80248525/'),
  specs=dict(footprintIn=([53.9,29.5,33.1],'ig','Listed as 53 7/8 × 29 1/2 × 33 1/8 in'), mattressSize=('Standard crib mattress, 27 1/2 × 52 in','ig'),
   mattressPositions=(2,'ig'), weightLimitLb=(50,'ig','Max. load'),
   convertsTo=('Toddler bed (conversion kit included)','ig'),
   material=('Solid wood with acrylic paint; bed rail in solid wood and fiberboard','ig'))),
 'graco-benton-drawer': dict(
  name='Graco Benton Convertible Crib with Drawer', brand='Graco', model='Benton Convertible Crib With Drawer (2236155)', subtype='Convertible',
  summary="A full-size crib with a storage drawer underneath, because nursery closets are never big enough. Four heights, 44 lb, and it goes all the way to a full-size bed with kits sold separately.",
  productUrl='https://www.gracobaby.com/benton-convertible-crib-with-drawer/SP_5173846.html',
  retailers=[{'name':'Amazon','url':'https://www.amazon.com/Graco-Benton-Convertible-Drawer-White/dp/B0B5JMV9QB'},{'name':'Walmart','url':'https://www.walmart.com/ip/Graco-Benton-5-in-1-Convertible-Baby-Crib-with-Drawer-White/1218126592'}],
  sources=dict(gb='https://www.gracobaby.com/benton-convertible-crib-with-drawer/SP_5173846.html'),
  specs=dict(footprintIn=([54.72,29.02,41.69],'gb','Listed as width 54.72 in, depth 29.02 in, height 41.69 in'),
   mattressSize=('Standard full-size crib mattress (sold separately)','gb'), mattressPositions=(4,'gb'), weightLb=(44,'gb'),
   bigKidBed=(True,'gb'), convertsTo=('Toddler bed, daybed and full-size bed (toddler guardrail and full-size kit sold separately)','gb'),
   material=('Pine wood, engineered wood and wood composites','gb'), greenguardGold=(True,'gb'))),
 'dream-on-me-aden-mini': dict(
  name='Dream On Me Aden 4-in-1 Mini Crib', brand='Dream On Me', model='Aden 4 in 1 Convertible Mini Crib (628)', subtype='Mini',
  summary="A pine mini crib with a 1 in pad in the box. Three heights and 40 lb; later it becomes a mini daybed or a twin bed with parts sold separately.",
  productUrl='https://www.dreamonme.com/products/cribs/mini-cribs/aden-convertible-4-in-1-mini-crib/',
  retailers=[{'name':'Amazon','url':'https://www.amazon.com/Dream-Me-Aden-Convertible-Natural/dp/B006Z2BZN8'},{'name':'Walmart','url':'https://www.walmart.com/ip/Dream-On-Me-Aden-4-in-1-Convertible-Mini-Crib-In-Cherry-Greenguard-Gold-Certified/19526127'}],
  sources=dict(da='https://www.dreamonme.com/products/cribs/mini-cribs/aden-convertible-4-in-1-mini-crib/',
   dm='https://www.dreamonme.com/vt1/wp-content/uploads/manuals/mini-cribs/Aden-4-in-1-Convertible-Mini-Crib-Manual.pdf'),
  specs=dict(footprintIn=([39,28,38],'da'),
   mattressSize=('Mini crib mattress, at least 37 3/4 × 23 3/4 in and no more than 2 in thick (1 in pad included)','dm'),
   mattressPositions=(3,'da'), weightLb=(40,'da'),
   useLimit=('When your child can climb out or reaches 35 in (89 cm)','dm'),
   bigKidBed=(True,'da'), convertsTo=('Mini daybed and twin bed (twin rails and bed frame sold separately)','da'),
   material=('New Zealand pinewood','da'))),
 'namesake-liberty': dict(
  name='Namesake Liberty 3-in-1 Spindle Crib', brand='Namesake', model='Liberty 3-in-1 Convertible Spindle Crib with Toddler Bed Conversion Kit (M7101)', subtype='Convertible',
  summary="A spindle crib in solid pine that weighs just 37.5 lb, with the toddler kit included. Four heights and a 50 lb limit.",
  productUrl='https://namesakehome.com/products/liberty-3-in-1-convertible-spindle-crib-with-toddler-bed-conversion-kit',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/namesake-liberty-3-in-1-spindle-crib-with-toddler-bed-conversion-kit/24105/1248644'},{'name':'Walmart','url':'https://www.walmart.com/ip/Namesake-Liberty-Wood-3-in-1-Convertible-Crib-in-Forest-Green/1503470564'}],
  sources=dict(nl='https://namesakehome.com/products/liberty-3-in-1-convertible-spindle-crib-with-toddler-bed-conversion-kit'),
  specs=dict(footprintIn=([55,30.5,41],'nl'), interiorIn=([52,28],'nl'), mattressPositions=(4,'nl'), weightLb=(37.5,'nl'), weightLimitLb=(50,'nl'),
   convertsTo=('Toddler bed and daybed (toddler kit included)','nl'),
   material=('Solid New Zealand pinewood (FSC certified)','nl'), greenguardGold=(True,'nl'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-27')
    _v.setdefault('lastChecked', '2026-12-27')
