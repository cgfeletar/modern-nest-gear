"""Dec 30, 2026: ready edits from docs/check-these.md. Stopping points and sizes from the brands' own manuals."""
CATEGORY = 'cribs'
IK = 'https://www.ikea.com/us/en/p/sniglar-crib-beech-50248541/'
SALS = 'https://images.salsify.com/image/upload/'
SHOP = 'https://cdn.shopify.com/s/files/1/1918/2975/files/'
KL = 'https://kalonstudios.com/shop/caravan/caravan-crib/'
BL_HELP = 'https://support.babyletto.com/hc/en-us/articles/360056941494-What-is-the-weight-limit-for-your-products'
MINI_NOTE = "Babyletto's help center says 30 lb for mini cribs. Its product page says 45 lb"
CLIMB = 'Child begins to climb out, or reaches 35 in'
CAN_CLIMB = 'Child can climb out, or reaches 35 in'
def manual(url, **specs):
    return dict(manualUrl=url, sources=dict(man=url), specs=specs)
EXTRA = {
 'ikea-sniglar': dict(productUrl=IK, retailers=[{'name': 'IKEA', 'url': IK}], sources=dict(ik=IK, z_ik=IK),
  summary="IKEA's plain solid beech crib. Two base heights, a standard 27 1/2 × 52 in mattress and a 50 lb max load, and one side comes off later on.",
  specs=dict(mattressPositions=(2, 'ik'), convertsTo=('Bed with one side off (conversion kit included)', 'ik', 'Once your child can climb in and out'),
   priceUsd=(129.99, 'z_ik', '', '2026-12-30'))),
 'davinci-kalani': manual(SALS + 's--MwOmNJeA--/fl_attachment/xcg6vnykfoogwqh2e9dr.pdf',
  mattressSize=('Standard crib mattress, at least 27 1/4 × 51 5/8 in', 'man', 'No more than 6 in thick')),
 'babyletto-hudson': manual(SALS + 's--Kve8DK4x--/fl_attachment/pgvjbwtgh7bp7otmpljw.pdf', useLimit=(CLIMB, 'man')),
 'babyletto-lolly': manual(SALS + 's--kv1HR0pG--/fl_attachment/zkzzfuagzzdkxrijiodt.pdf', useLimit=(CLIMB, 'man')),
 # The brand's own numbers disagree on a limit, so the lower one shows.
 'babyletto-gelato-mini': dict(sources=dict(bhelp=BL_HELP), specs=dict(weightLimitLb=(30, 'bhelp', MINI_NOTE))),
 'babyletto-origami-mini': dict(sources=dict(bhelp=BL_HELP), specs=dict(weightLimitLb=(30, 'bhelp', MINI_NOTE))),
 'delta-children-essex': manual('https://cdn.shopify.com/s/files/1/0522/6912/1736/files/44007-W103150_F_-Essex4in1Crib_5cd55020-b9e0-44f2-8cc5-012d4ebc0f57.pdf',
  weightLimitLb=(50, 'man', 'Toddler bed. Delta gives no limit for the crib')),
 'oeuf-sparrow': manual(SHOP + 'AI_Sparrow_Crib_v4.pdf', useLimit=(CAN_CLIMB, 'man')),
 'oeuf-classic': manual(SHOP + 'AI__70603_RevA1_Classic_Crib_Sides_3CR001_-_wood_legs.pdf', useLimit=(CAN_CLIMB, 'man')),
 'nursery-works-vetro': dict(retailers=[{'name': 'Perigold', 'url': 'https://www.perigold.com/furniture/pdp/nursery-works-vetro-crib-nwk1222.html'},
  {'name': 'Nursery Works', 'url': 'https://nurseryworks.net/products/vetro-crib'}]),
 'stokke-sleepi-bed': dict(manualUrl='https://www.stokke.com/on/demandware.static/-/Sites-stokke-master-catalog/en_US/v1798612299298/documents/inriverdocuments/1054090%20Stokke%20Sleepi%20V3%20user%20guide%20-%20WEB.pdf',
  sources=dict(man='https://www.stokke.com/on/demandware.static/-/Sites-stokke-master-catalog/en_US/v1798612299298/documents/inriverdocuments/1054090%20Stokke%20Sleepi%20V3%20user%20guide%20-%20WEB.pdf',
   sm='https://support.stokke.com/hc/en-us/articles/47107436452625-Commonly-requested-measurements'),
  specs=dict(useLimit=('As a crib: child can climb out, or reaches 35 in', 'man'), mattressPositions=(4, 'sm'))),
 'kalon-caravan': dict(productUrl=KL, manualUrl='https://kalonstudios.com/wp-content/uploads/2023/04/Assembly-Booklet-Caravan.pdf',
  sources=dict(kc=KL, man='https://kalonstudios.com/wp-content/uploads/2023/04/Assembly-Booklet-Caravan.pdf'),
  specs=dict(useLimit=('Child can climb out', 'man', "Kalon doesn't give a height"))),
 'davinci-otto-mini': manual(SALS + 's--mlJ4d_bn--/fl_attachment/oqpkeywutxvres7anqpf.pdf',
  wheels=(False, 'man', "The manual's parts list has legs and feet, no casters")),
 'davinci-charlie-folding-mini': dict(manualUrl=SALS + 's--QU5JVK6_--/fl_attachment/qn0memo0uslxjuezcxzd.pdf',
  specs=dict(wheels=(True, 'cf', 'Wheels lock to keep the crib in place. The manual says to remove them when baby can stand up'))),
}
