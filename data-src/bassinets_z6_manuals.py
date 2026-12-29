"""Dec 29, 2026: Baby Delight's own limit. Its newer manuals say 30 lb, its product page 20: lower number shown (rule A)."""
CATEGORY = 'bassinets'
B = 'https://www.babydelight.com/products/beside-me%E2%84%A2-dreamer-bassinet-bedside-sleeper-tan-sherpa'
EXTRA = {
 'baby-delight-beside-me-dreamer': dict(sources=dict(lim=B), specs=dict(weightLimitLb=(20, 'lim', "Some Baby Delight manuals say 30 lb. We show the lower number; go by the label on yours"),
  useLimit=('Baby pushes up on hands and knees, or reaches 20 lb', 'lim'))),
}
