"""Give the Featured In The Media grid (template 1184) a fixed max width and switch the homepage to the template.
usage: python3 media/width_fix.py"""
import json, sys, os, copy, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lv import req
CSS = '/*mx-width*/selector{max-width:1180px;margin-left:auto;margin-right:auto}/*mx-width*/'

# 1. template grid: max width 1180px, centred
t = req('GET', 'wp/v2/elementor_library/1184?context=edit')
d = json.loads(t['meta']['_elementor_data']); g = d[0]
css = g['settings'].get('custom_css') or ''
if '/*mx-width*/' not in css:
    g['settings']['custom_css'] = (css + '\n' + CSS).strip()
    req('POST', 'wp/v2/elementor_library/1184', {'meta': {'_elementor_data': json.dumps(d)}})
print('template 1184 grid max-width set')

# 2. homepage: replace its own copy of the grid with the shared template (same widget other pages use)
sy = json.loads(req('GET', 'wp/v2/pages/1295?context=edit&_fields=meta')['meta']['_elementor_data'])
def walk(e, f):
    f(e)
    for c in e.get('elements', []): walk(c, f)
tw = []
for s in sy: walk(s, lambda e: tw.append(e) if e.get('widgetType') == 'template' and str(e['settings'].get('template_id')) == '1184' else None)
widget = copy.deepcopy(tw[0]); widget['id'] = '%07x' % random.getrandbits(28)
p = req('GET', 'wp/v2/pages/609?context=edit&_fields=modified,meta'); hd = json.loads(p['meta']['_elementor_data'])
def parent_of(e, i):
    for c in e.get('elements', []):
        if c.get('id') == i: return e
        r = parent_of(c, i)
        if r: return r
par = None
for s in hd:
    par = par or parent_of(s, '0245256')
if par:
    par['elements'] = [widget if c['id'] == '0245256' else c for c in par['elements']]
    req('POST', 'wp/v2/pages/609', {'meta': {'_elementor_data': json.dumps(hd)}})
    print('homepage now uses template 1184 (was its own copy)')
else:
    print('homepage grid 0245256 not found – already switched?')
req('DELETE', 'elementor/v1/cache'); print('elementor css cache cleared')
