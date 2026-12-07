CATEGORY = 'cribs'
PRODUCTS = {
 'babyletto-gelato': dict(
  name='Babyletto Gelato 4-in-1 Crib', brand='Babyletto', model='Gelato 4-in-1 Convertible Crib with Toddler Bed Conversion Kit', subtype='Convertible',
  summary="The full-size Gelato, with contrast feet. Light for its size at 46.3 lb; toddler kit included, full-size bed kit extra.",
  productUrl='https://babyletto.com/products/gelato-4-in-1-convertible-crib-with-toddler-bed-conversion-kit',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/babyletto-gelato-4-in-1-convertible-crib-with-conversion-kit/14242/30270'}],
  sources=dict(gf='https://babyletto.com/products/gelato-4-in-1-convertible-crib-with-toddler-bed-conversion-kit'),
  specs=dict(footprintIn=([55,31,35.25],'gf'), interiorIn=([52,28],'gf'), mattressPositions=(4,'gf'), weightLb=(46.29,'gf'), weightLimitLb=(50,'gf'),
   bigKidBed=(True,'gf'), convertsTo=('Toddler bed, daybed and full-size bed (toddler kit included; full-size kit M5789 sold separately)','gf'),
   material=('Solid New Zealand pine','gf'), greenguardGold=(True,'gf'))),
 'babyletto-palma': dict(
  name='Babyletto Palma 4-in-1 Crib', brand='Babyletto', model='Palma 4-in-1 Convertible Crib with Toddler Bed Conversion Kit', subtype='Convertible',
  summary="A tall headboard in acacia veneer over solid pine. At 44.5 in it's one of the taller cribs here; toddler kit included, full-size kit extra.",
  productUrl='https://babyletto.com/products/palma-4-in-1-convertible-crib-with-toddler-bed-conversion-kit',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/babyletto-palma-4-in-1-convertible-crib-with-toddler-bed-conversion-kit/15801/2094871'},{'name':'Target','url':'https://www.target.com/p/-/A-1006630318'}],
  sources=dict(bp='https://babyletto.com/products/palma-4-in-1-convertible-crib-with-toddler-bed-conversion-kit'),
  specs=dict(footprintIn=([55.5,29.5,44.5],'bp'), interiorIn=([52,28],'bp'), mattressPositions=(4,'bp'), weightLb=(75,'bp'), weightLimitLb=(50,'bp'),
   bigKidBed=(True,'bp'), convertsTo=('Toddler bed, daybed and full-size bed (toddler kit included; full-size kit M7689 sold separately)','bp'),
   material=('Solid New Zealand pine; headboard in acacia veneered TSCA compliant engineered wood','bp'), greenguardGold=(True,'bp'))),
 'davinci-otto-mini': dict(
  name='DaVinci Otto 3-in-1 Mini Crib', brand='DaVinci', model='Otto 3-in-1 Convertible Mini Crib with 4" Mattress', subtype='Mini',
  summary="The Otto shrunk to mini size, and it comes with a real 4 in mattress instead of a thin pad. Four heights; toddler kit extra.",
  productUrl='https://davincibaby.com/products/otto-3-in-1-convertible-mini-crib-with-4-mattress',
  retailers=[{'name':'Babylist','url':'https://www.babylist.com/gp/davinci-otto-3-in-1-convertible-mini-crib-with-4-mattress/28394/1304621'},{'name':'Target','url':'https://www.target.com/p/davinci-otto-3-in-1-convertible-mini-crib-with-4-mattress/-/A-1007266607'}],
  sources=dict(om='https://davincibaby.com/products/otto-3-in-1-convertible-mini-crib-with-4-mattress'),
  specs=dict(footprintIn=([38.5,25.5,34.75],'om'), mattressSize=('Mini crib mattress, 24 × 38 in (4 in mattress included)','om'),
   interiorIn=([37,24],'om'), mattressPositions=(4,'om'), weightLb=(51.5,'om'), weightLimitLb=(45,'om'),
   convertsTo=('Toddler bed and daybed (toddler kit M22599 sold separately)','om'), greenguardGold=(True,'om'))),
 'davinci-charlie-folding-mini': dict(
  name='DaVinci Charlie Folding Mini Crib', brand='DaVinci', model='Charlie Folding Portable 3-in-1 Mini Crib (M12898)', subtype='Mini',
  summary="A folding mini crib on locking wheels with a 1 in pad in the box. Later it becomes a twin bed with a kit sold separately.",
  productUrl='https://davincibaby.com/products/charlie-folding-portable-3-in-1-mini-crib',
  retailers=[{'name':'Babylist','url':'https://babylist.com/gp/davinci-charlie-folding-portable-3-in-1-mini-crib/38213/1472108'},{'name':'Target','url':'https://www.target.com/p/product/-/A-1007124776'}],
  sources=dict(cf='https://davincibaby.com/products/charlie-folding-portable-3-in-1-mini-crib'),
  specs=dict(footprintIn=([40.25,25.25,43.5],'cf'), mattressSize=('Mini crib mattress, 24 × 38 in (1 in waterproof pad included)','cf'),
   interiorIn=([37,24],'cf'), mattressPositions=(4,'cf'), weightLb=(53.5,'cf'), weightLimitLb=(45,'cf'),
   bigKidBed=(True,'cf'), convertsTo=('Twin bed (kit M5789 sold separately)','cf'), wheels=(True,'cf','Wheels lock to keep the crib in place'),
   greenguardGold=(True,'cf'))),
}
for _v in PRODUCTS.values():
    _v.setdefault('recallChecked', '2026-12-06')
