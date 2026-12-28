"""Buyer stats added Dec 28, 2026, read from pages we already cite. '@key' = same source as that spec."""
CATEGORY = 'car-seats'
EXTRA = {}
def put(slug, **k): EXTRA.setdefault(slug, dict(specs={}))['specs'].update(k)
for s in ('britax-galaxy360-slim britax-highpoint britax-one4life-clicktight britax-poplar chicco-kidfit-cleartex-plus chicco-onefit-cleartex clek-fllo clek-foonf clek-liing '
          'clek-ozzi cybex-cloud-t maxi-cosi-emme-360 maxi-cosi-peri-180 nuna-aace nuna-exec-next nuna-pipa-rx uppababy-aria-v2 uppababy-mesa-v3').split():
    put(s, noAddedFr=(True, '@materials'))
for s in ('britax-galaxy360-slim britax-highpoint britax-poplar chicco-gofit-plus chicco-onefit-cleartex clek-liing cosco-scenera-extend cybex-cloud-t cybex-solution-g2 '
          'evenflo-gotime-lx maxi-cosi-emme-360 nuna-exec-next').split():
    put(s, coverWashable=(True, '@materials'))
for s in 'cosco-scenera-extend maxi-cosi-emme-360 maxi-cosi-peri-180 uppababy-aria-v2 uppababy-mesa-v3'.split():
    put(s, fmvss213a=(True, '@sideImpact'))
for s in 'chicco-keyfit-35 cybex-aton-g2 cybex-cloud-t doona-plus maxi-cosi-peri-180 nuna-pipa-rx nuna-pipa-urbn'.split():
    put(s, installNoBase=(True, '@installMethods'))
for s in 'clek-liing uppababy-aria-v2 uppababy-mesa-v3'.split():
    put(s, installNoBase=(True, '@installMethods', 'With a European belt path'))
