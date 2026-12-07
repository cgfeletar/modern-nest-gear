CATEGORY = 'cribs'
PRODUCTS = {
 'kalon-caravan': dict(
  name='Kalon Studios Caravan Crib', brand='Kalon Studios', model='Caravan Crib', subtype='Convertible',
  summary="Solid ash, white oak or walnut with a plant-based oil finish, made in Europe. It works as a three-walled toddler bed with no kit; the Divan kit is extra.",
  productUrl='https://kalonstudios.com/shop/caravan-crib/',
  retailers=[{'name':'Modern Nursery','url':'https://www.modernnursery.com/products/kalon-studios-caravan-crib'}],
  sources=dict(kc='https://kalonstudios.com/shop/caravan-crib/?pp=1'),
  specs=dict(footprintIn=([54.5,30,34],'kc'), mattressSize=('Standard crib mattress, at least 27 1/4 × 51 5/8 in, 4 to 6 in thick','kc'),
   mattressPositions=(2,'kc','Mattress support 18.7 in or 7.5 in from the floor'),
   convertsTo=('Three-walled toddler bed as-is; Caravan Divan with conversion kit (sold separately)','kc'),
   material=('Solid ash, white oak or black walnut; plant-based oil/wax finish','kc'))),
 'ubabub-nifty-timber': dict(
  name='Ubabub Nifty Timber 3-in-1 Crib', brand='Ubabub', model='Nifty Timber 3-in-1 Crib (US0310)', subtype='Convertible',
  summary="Chunky flat slats and flared legs, very mid-century. It's heavy at 104 lb, with four mattress heights and a toddler kit sold separately.",
  productUrl='https://babyletto.com/products/nifty-timber-3-in-1-crib',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/ubabub-nifty-timber-3-in-1-crib/15452/272990'},{'name':'Albee Baby','url':'https://www.albeebaby.com/products/ubabub-nifty-timber-3-in-1-crib-warm-white-finish'}],
  sources=dict(un='https://babyletto.com/products/nifty-timber-3-in-1-crib'),
  specs=dict(footprintIn=([54.5,31.75,35.5],'un'), interiorIn=([52,28],'un'), mattressPositions=(4,'un'), weightLb=(104,'un'), weightLimitLb=(50,'un'),
   convertsTo=('Toddler bed and daybed (toddler kit UB0399 sold separately)','un'),
   material=('American poplar hardwood, walnut veneer and TSCA certified engineered wood','un'), greenguardGold=(True,'un'))),
 'davinci-otto': dict(
  name='DaVinci Otto 3-in-1 Crib', brand='DaVinci', model='Otto 3-in-1 Convertible Crib', subtype='Convertible',
  summary="DaVinci's mid-century crib with flared legs and solid slats. Four mattress heights; the toddler kit is extra.",
  productUrl='https://davincibaby.com/products/otto-3-in-1-convertible-crib',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/davinci-otto-3-in-1-convertible-crib/25406/1173644'},{'name':'Target','url':'https://www.target.com/p/davinci-otto-3-in-1-convertible-crib-walnut/-/A-1007266038'}],
  sources=dict(do='https://davincibaby.com/products/otto-3-in-1-convertible-crib'),
  specs=dict(footprintIn=([53.5,29.25,35],'do'), interiorIn=([52,28],'do'), mattressPositions=(4,'do'), weightLb=(52,'do'), weightLimitLb=(50,'do'),
   convertsTo=('Toddler bed and daybed (toddler kit M12599 sold separately)','do'),
   material=('Solid New Zealand pine and TSCA compliant engineered wood','do'), greenguardGold=(True,'do'))),
 'babyletto-scoot': dict(
  name='Babyletto Scoot 3-in-1 Crib', brand='Babyletto', model='Scoot 3-in-1 Convertible Crib with Toddler Bed Conversion Kit', subtype='Convertible',
  summary="Angled, tapered feet and a two-tone option. Solid pine, and the toddler bed kit comes in the box.",
  productUrl='https://babyletto.com/products/scoot-3-in-1-convertible-crib-with-toddler-bed-conversion-kit',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/babyletto-scoot-3-in-1-convertible-crib-with-toddler-bed-conversion-kit/13742/22011'},{'name':'Target','url':'https://www.target.com/p/-/A-1007301175'}],
  sources=dict(bs='https://babyletto.com/products/scoot-3-in-1-convertible-crib-with-toddler-bed-conversion-kit'),
  specs=dict(footprintIn=([54,30.25,35],'bs'), interiorIn=([52,28],'bs'), mattressPositions=(4,'bs'), weightLb=(60,'bs'), weightLimitLb=(50,'bs'),
   convertsTo=('Toddler bed and daybed (toddler bed kit included)','bs'),
   material=('Solid New Zealand pine','bs'), greenguardGold=(True,'bs'))),
 'stokke-sleepi-bed': dict(
  name='Stokke Sleepi Bed', brand='Stokke', model='Sleepi 2-in-1 Bed (V3)', subtype='Convertible',
  summary="The oval beech crib. Stokke rates it from newborn to 5 years; take one side off and it's a toddler bed. It needs Stokke's own oval mattress.",
  productUrl='https://www.stokke.com/USA/en-us/591602.html',
  retailers=[{'name':'Albee Baby','url':'https://www.albeebaby.com/products/stokke-2023-sleepi-bed-hazy-grey'}],
  sources=dict(sl='https://www.stokke.com/USA/en-us/591602.html'),
  specs=dict(footprintIn=([55.5,29.1,33.1],'sl','Stokke lists W 29.1 × H 33.1 × D 55.5 in'),
   mattressSize=('Stokke Sleepi Bed mattress (oval; sold separately)','sl'), weightLb=(47.4,'sl'),
   weightLimitLb=(264,'sl','Stokke lists "suitable for weight 120 kg / 264 lbs" and ages 0 to 60 months'),
   convertsTo=('Toddler bed (remove one side)','sl'),
   material=('Beech wood; curved parts beech laminate; plates beech plywood','sl'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-06')
