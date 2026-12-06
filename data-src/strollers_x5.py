CATEGORY = 'strollers'
# Brand wins (Dec 6 rule): no "sources disagree" note when the brand states the value.
EXTRA = {
 'bob-revolution-flex-3': dict(dropConflicts=['weightLb']),
 'bugaboo-fox-5': dict(dropConflicts=['seatLimitLb']),
 'chicco-corso-le': dict(dropConflicts=['flatForNewborn']),
 'cybex-gazelle-s': dict(dropConflicts=['weightLb']),
 'graco-ready2grow-2': dict(dropConflicts=['weightLb']),
 'nuna-triv-next': dict(dropConflicts=['unfoldedIn']),
 'uppababy-ridge-v2': dict(dropConflicts=['weightLb']),
 'nuna-demi-next': dict(sources=dict(ndu='https://nunababy.com/usa/demi-next-stroller'),
  specs=dict(unfoldedIn=([39.5,24,43.5],'ndu'), foldedIn=([23.5,24,35],'ndu')), dropConflicts=['unfoldedIn']),
 'gb-pockit-plus-all-city': dict(specs=dict(weightLb=(13.2,'gb','Listed as 6 kg')), dropConflicts=['weightLb']),
 'evenflo-pivot-xpand': dict(specs=dict(weightLb=(30.7,'ev','Evenflo page as of Dec 6, 2026'))),
 'joolz-aer2': dict(sources=dict(cpja='https://www.cpsc.gov/recalls/2026/joolz-recalls-aer2-car-seat-adapters-for-strollers-due-to-risk-of-serious-injury-from-fall-hazard'),
  specs=dict(carSeatCompat=('Select Nuna, Cybex and Maxi-Cosi with Joolz Aer2 adapters (sold separately). Joolz recalled those adapters in June 2026; the stroller itself is not part of the recall','cpja'))),
 'bugaboo-butterfly-2': dict(
  summary="A 16 lb travel stroller that folds small enough for most overhead bins. Bugaboo says the seat goes from lay-flat to fully upright, and it lists one handlebar height: 40.3 in.",
  specs=dict(recline=('Lay-flat to fully upright','bes'), flatForNewborn=('Yes. Bugaboo lists a lay-flat seat angle and use from birth','bes'))),
}
