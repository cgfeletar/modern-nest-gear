"""Dec 30, 2026: fuller stopping points, found while writing SNOO vs. Cradlewise."""
CATEGORY = 'bassinets'
EXTRA = {
 'snoo-smart-sleeper': dict(sources=dict(fda='https://www.happiestbaby.com/pages/fda'), specs=dict(
  useLimit=('Baby can push up on hands and knees, sit, kneel or pull up, or reaches 6 months, whichever comes first', 'fda'))),
 'cradlewise-smart-crib': dict(sources=dict(v11='https://assets.cradlewise.com/ebooks/user-manual-V11.pdf'), specs=dict(
  useLimit=('Bassinet mode: baby begins to push up on hands and knees, or reaches 18 lb, whichever comes first. Crib mode: child can climb out, or reaches 35 in', 'v11', "Cradlewise's FAQ also says to leave bassinet mode after about 5 months"))),
}
