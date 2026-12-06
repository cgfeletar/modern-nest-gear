CATEGORY = 'strollers'
PRODUCTS = {
 'joovy-zoom-360-ultralight': dict(
  name='Joovy Zoom 360 Ultralight', brand='Joovy', model='Zoom 360 Ultralight', subtype='Jogging',
  summary="A budget jogger with a 75 lb seat limit and air-filled tires. The handlebar is fixed at 41 in, which tall runners tend to notice.",
  recall='resolved', recallUrl='https://www.cpsc.gov/Recalls/2022/Joovy-Recalls-Zoom-360-Ultralight-Jogging-Strollers-Due-to-Fall-Hazard-Recall-Alert',
  recallNote='In October 2021, Joovy recalled Zoom 360 Ultralight strollers with SKU 8060, 8061, 8067 or 8069 and a batch date from March to October 2020 (front wheel bearing). The SKU and batch are on the label inside the leg.',
  productUrl='https://www.target.com/p/joovy-zoom-360-ultralight-jogging-single-stroller-red/-/A-84793382',
  retailers=[{'name':'Target','url':'https://www.target.com/p/joovy-zoom-360-ultralight-jogging-single-stroller-red/-/A-84793382'}],
  sources=dict(albee='https://www.albeebaby.com/joovy-zoom-360-ultralight-jogging-stroller-black.html', tgt='https://www.target.com/p/joovy-zoom-360-ultralight-jogging-single-stroller-red/-/A-84793382', tgt2='https://www.target.com/p/-/A-84930709', bl='https://babylist.com/gp/joovy-zoom360-ultralight-jogger/15819/79442'),
  specs=dict(weightLb=(25.7,'albee'), foldedIn=([34,25,19],'albee'), unfoldedIn=([54,25,46],'albee','Front wheel locked; 49 in long unlocked'),
   handlebarMinIn=(41,'bl','Fixed height'), handlebarMaxIn=(41,'bl','Fixed height'), seatLimitLb=(75,'tgt'), childHeightMaxIn=(44,'tgt2','Answered by Joovy customer support'),
   flatForNewborn=('No. Seat from 3 months; from birth with a car seat adapter','tgt2'), wheels=('Air-filled, 12 in front','tgt'))),
 'baby-jogger-city-tour-2': dict(
  name='Baby Jogger City Tour 2', brand='Baby Jogger', model='City Tour 2', subtype='Travel',
  summary="A 14.3 lb travel stroller that folds to carry-on size with one step. The seat limit is 45 lb, lower than most, and it's for babies 6 months and up without a car seat.",
  productUrl='https://target.com/p/baby-jogger-city-tour-2-ultra-compact-single-stroller-jet/-/A-76612665',
  retailers=[{'name':'Target','url':'https://target.com/p/baby-jogger-city-tour-2-ultra-compact-single-stroller-jet/-/A-76612665'}],
  sources=dict(albee='https://albeebaby.com/baby-jogger-city-tour-2-stroller-jet.html', albee2='https://www.albeebaby.com/collections/strollers/products/baby-jogger-city-tour-2-ultra-compact-travel-stroller-belly-bar-bundle-jet', tgt='https://target.com/p/baby-jogger-city-tour-2-ultra-compact-single-stroller-jet/-/A-76612665', bl='https://babylist.com/gp/baby-jogger-city-tour-2-single-stroller/15019/184740', sb='https://www.snugglebugz.ca/learning_centre/baby-jogger-city-tour-2-stroller-review'),
  specs=dict(weightLb=(14.3,'albee'), foldedIn=([21.6,16.9,6.8],'albee','Listed as 6.8 H × 16.9 W × 21.6 L'), unfoldedIn=([33,23,40],'albee2'),
   seatLimitLb=(45,'tgt'), flatForNewborn=('No. Seat from 6 months; from birth with an infant car seat','albee2'),
   carSeatCompat=('Baby Jogger City GO and Graco click-connect, with adapter','bl')),
  conflicts=[('foldedIn',[23,19.4,7.4],'sb')]),
 'cybex-priam': dict(
  name='Cybex Priam', brand='Cybex', model='Priam', subtype='Full-size',
  summary="A premium full-size stroller with big 12.25 in rear wheels and a handle that reaches 45 in. The seat is for 6 months and up, so newborns ride in the cot or a Cybex car seat.",
  productUrl='https://www.cybex-online.com/en/us/p/st-pl-priam-5.html',
  retailers=[{'name':'Pottery Barn Kids','url':'https://www.potterybarnkids.com/products/cybex-priam-stroller/'},{'name':'Bloomingdale\'s','url':'https://www.bloomingdales.com/shop/product/p?ID=6046924'}],
  sources=dict(cy='https://www.cybex-online.com/en/us/p/st-pl-priam-5.html', cy2='https://www.cybex-online.com/en/us/p/10108372.html', cyf='https://www.cybex-online.com/en/us/p/10090628.html', cyf2='https://www.cybex-online.com/en/us/p/10090626.html', pbk='https://www.potterybarnkids.com/products/cybex-priam-stroller/'),
  specs=dict(weightLb=(28.4,'cy'), foldedIn=([15,23.6,37.4],'cy'), unfoldedIn=([36.2,23.6,44.9],'cy','Length 32.6 to 36.2 in and height 39.1 to 44.9 in, depending on settings'),
   handlebarMaxIn=(45,'pbk'), seatLimitLb=(55,'cy2'), basketLimitLb=(11,'pbk'), oneHandFold=(True,'cyf2'),
   suspension=('All-wheel','cyf'), wheels=('7.25 in front, 12.25 in rear','pbk'),
   flatForNewborn=('With Priam carry cot or a CYBEX infant car seat; seat from 6 months','cy2'), carSeatCompat=('Any CYBEX infant car seat, adapters included','pbk'))),
}
