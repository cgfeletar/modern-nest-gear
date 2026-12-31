"""Writes product JSON files from compact research entries.
Each spec: key -> (value, source_key) or (value, source_key, note). Sources are named per product."""
import json, os, sys
import os
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'content', 'products')
TODAY = '2026-12-06'
RECALL_CHECKED = '2026-12-05'

# Pack and plays that used to be listed as bassinets (Caitlyn, Dec 31, 2026). Their data is in travelcribs_1.py now.
MOVED = {('bassinets', x) for x in ('uppababy-remi', 'uppababy-remi-v2', 'bugaboo-stardust', 'guava-lotus-bassinet-crib-bundle')}

def write(slug, cat, d):
    if (cat, slug) in MOVED: return
    src = d['sources']
    specs = {}
    for k, v in d['specs'].items():
        val, s = v[0], v[1]
        # '@includes' means "same source as this product's includes spec".
        e = {'value': val, 'source': src[d['specs'][s[1:]][1]] if s.startswith('@') else src[s]}
        if len(v) > 2 and v[2]: e['note'] = v[2]
        if len(v) > 3: e['asOf'] = v[3]
        specs[k] = e
    out = {
        'name': d['name'], 'brand': d['brand'], 'model': d['model'], 'category': cat, 'subtype': d['subtype'],
        'summary': d['summary'], 'lastChecked': d.get('lastChecked', TODAY),
        'recall': {'status': d.get('recall', 'none'), 'checkedAt': d.get('recallChecked', RECALL_CHECKED), **({'url': d['recallUrl']} if d.get('recallUrl') else {}), **({'note': d['recallNote']} if d.get('recallNote') else {}), **({'investigation': d['investigation']} if d.get('investigation') else {}), **({'abroad': d['recallAbroad']} if d.get('recallAbroad') else {})},
        # Left out when the brand has no page for it anymore.
        **({'productUrl': d['productUrl']} if d.get('productUrl') else {}),
        'retailers': d['retailers'],
        'specs': specs,
        'conflicts': [{'spec': c[0], 'otherValue': c[1], 'source': src[c[2]]} for c in d.get('conflicts', [])],
    }
    if d.get('manualUrl'): out['manualUrl'] = d['manualUrl']
    if d.get('previousVersion'): out['previousVersion'] = d['previousVersion']
    # (name, price, sourceKey, asOf[, neededFor])
    if d.get('addOns'): out['addOns'] = [{'name': a[0], 'price': a[1], 'source': src[a[2]], 'asOf': a[3], **({'neededFor': a[4]} if len(a) > 4 else {})} for a in d['addOns']]
    os.makedirs(f'{REPO}/{cat}', exist_ok=True)
    with open(f'{REPO}/{cat}/{slug}.json', 'w') as f:
        json.dump(out, f, indent=2, ensure_ascii=False); f.write('\n')

if __name__ == '__main__':
    import importlib.util
    allp = {}
    for path in sys.argv[1:]:
        spec = importlib.util.spec_from_file_location('m', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for slug, d in getattr(m, 'PRODUCTS', {}).items():
            allp[slug] = (m.CATEGORY, d)
        # EXTRA entries enrich products defined earlier: new sources and specs, overrides, removals.
        for slug, e in getattr(m, 'EXTRA', {}).items():
            cat, d = allp[slug]
            d['sources'] = {**d['sources'], **e.get('sources', {})}
            d['specs'] = {k: v for k, v in {**d['specs'], **e.get('specs', {})}.items() if k not in e.get('drop', [])}
            d['conflicts'] = [c for c in d.get('conflicts', []) if c[0] not in e.get('drop', []) and c[0] not in e.get('dropConflicts', [])] + e.get('conflicts', [])
            for k in ('name', 'model', 'productUrl', 'manualUrl', 'summary', 'retailers', 'addOns', 'lastChecked', 'recallChecked', 'previousVersion'):
                if k in e: d[k] = e[k]
        print(path)
    for slug, (cat, d) in allp.items():
        write(slug, cat, d)
    print(len(allp), 'products written')
