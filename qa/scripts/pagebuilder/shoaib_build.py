"""Build the Shoaib Mughal page (/about/shoaib-mughal/) from the doc + existing sections.
usage: python3 -I shoaib_build.py <photo_media_id> <photo_url>   -> out_shoaib.json"""
import json, copy, random, re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
photo_id, photo_url = int(sys.argv[1]), sys.argv[2]
rows = json.load(open(f'{D}/shoaib.json'))
SH = json.loads(json.load(open(f'{D}/src_2627.json'))['meta']['_elementor_data'])   # Shopify SEO (hero, CTA, featured, contact)
SY = json.loads(json.load(open(f'{D}/src_1295.json'))['meta']['_elementor_data'])   # Sydney (case studies)
TY = json.load(open(f'{D}/src_3016_data.json'))                                       # thank-you page (video section)
RV = json.load(open(f'{D}/src_2052_data.json'))                                       # reviews section source
WHITE, LIGHT = 'globals/colors?id=647368d', 'globals/colors?id=5f84db0'

def nid(): return '%07x' % random.getrandbits(28)
def reid(e):
    e['id'] = nid()
    for c in e.get('elements', []): reid(c)
def find(e, i):
    if e.get('id') == i: return e
    for c in e.get('elements', []):
        r = find(c, i)
        if r: return r
def clone(e, title=None):
    c = copy.deepcopy(e); reid(c)
    if title is not None: c['settings']['title'] = title
    return c
def bg(sec, g):
    sec['settings']['background_background'] = 'classic'
    sec['settings'].setdefault('__globals__', {})['background_color'] = g

# ---------- hero: photo left, intro right (standard navy hero)
hero = copy.deepcopy(SH[0]); b = rows[1][1]
txt = find(hero, '4ce8642'); right = find(hero, 'b266940')
h1, sub, para = find(hero, '0cbb755'), find(hero, '9e7a157'), find(hero, 'c0dd6aa')
btns = find(hero, '15b74e7'); btns['elements'] = [e for e in btns['elements'] if e['id'] == 'ccca3ab']
h1['settings']['title'] = b[0]['text']
sub['settings']['title'] = b[1]['text']
company = clone(sub, b[2]['text'])
paras = [clone(para, x['html']) for x in b[3:] if x['t'] == 'p']
txt['elements'] = [h1, sub, company] + paras + [btns]
right['elements'] = [{'id': nid(), 'elType': 'widget', 'widgetType': 'image', 'elements': [], 'settings': {
    'image': {'url': photo_url, 'id': photo_id, 'alt': 'Shoaib Mughal', 'source': 'library', 'size': ''},
    'image_size': 'full', 'width': {'unit': '%', 'size': 100, 'sizes': []},
    'image_border_radius': {'unit': 'px', 'top': '16', 'right': '16', 'bottom': '16', 'left': '16', 'isLinked': True}}}]
hero['elements'] = [right, txt]

# ---------- video + bio
vs = copy.deepcopy(TY[3]); vs['settings']['_title'] = 'Founder Video and Bio'
video = [e for e in vs['elements'] if e.get('widgetType') == 'video'][0]
video['settings']['youtube_url'] = 'https://www.youtube.com/watch?v=zpsyhZISbvo'
ptmpl = [e for e in vs['elements'] if e.get('widgetType') == 'heading'][1]
bio = [clone(ptmpl, x['html']) for x in rows[2][0] if x['t'] == 'p']
for p in bio: p['settings']['align'] = 'left'; [p['settings'].pop(k, None) for k in ('_padding', '_padding_tablet', '_padding_mobile')]
for k in ('_padding', '_padding_tablet', '_padding_mobile'): video['settings'].pop(k, None)
col = lambda els: {'id': nid(), 'elType': 'container', 'isInner': True, 'elements': els, 'settings': {
    'content_width': 'full', 'flex_direction': 'column', 'width': {'unit': '%', 'size': 50, 'sizes': []},
    'width_tablet': {'unit': '%', 'size': 100, 'sizes': []}, 'flex_justify_content': 'center'}}
vs['settings'].update({'flex_direction': 'row', 'flex_direction_tablet': 'column', 'flex_align_items': 'center',
                       'flex_gap': {'column': '40', 'row': '24', 'isLinked': False, 'unit': 'px', 'size': 40}})
vs['elements'] = [col([video]), col(bio)]
for k in [k for k in vs['settings'] if k.startswith('background_') or k.startswith('background_overlay')]: vs['settings'].pop(k)
vs['settings']['css_classes'] = ''
for k in [k for k in vs['settings'] if k.startswith('padding_')]: vs['settings'].pop(k)   # standard: 100px 10px (mobile 40px 10px)
vs['settings']['padding'] = {'unit': 'px', 'top': '100', 'right': '10', 'bottom': '100', 'left': '10', 'isLinked': False}
vs['settings']['padding_mobile'] = {'unit': 'px', 'top': '40', 'right': '10', 'bottom': '40', 'left': '10', 'isLinked': False}
bg(vs, WHITE)
for p_ in bio:
    p_['settings'].setdefault('__globals__', {}).update({'title_color': 'globals/colors?id=text', 'typography_typography': 'globals/typography?id=text'})
    p_['settings'].pop('title_color', None)

# ---------- reviews (light blue), "Let's Talk" -> the contact section on this page
rv = copy.deepcopy([s for s in RV if 'What Sydney Businesses Say' in json.dumps(s)][0]); bg(rv, LIGHT)
def fixbtn(e):
    if e.get('widgetType') == 'button' and 'Let' in str(e['settings'].get('text', '')):
        e['settings']['link'] = {'url': '#contact', 'is_external': '', 'nofollow': '', 'custom_attributes': ''}
    for c in e.get('elements', []): fixbtn(c)
fixbtn(rv)

# ---------- CTA
cta = copy.deepcopy(SH[9]); b = rows[4][0]
find(cta, '9209c3a')['settings']['title'] = b[0]['text']; find(cta, '9d972da')['settings']['title'] = b[1]['html']

# ---------- case studies (navy) + featured in the media (light blue)
cs = copy.deepcopy(SY[3]); fm = copy.deepcopy(SH[4])

# ---------- contact (white), anchor #contact
ct = copy.deepcopy(SH[15]); b = rows[7][0]
find(ct, 'aeed65f')['settings']['title'] = b[0]['text']
find(ct, 'f392ea2')['settings']['title'] = b[1]['text']
ps = [x for x in b[2:] if x['t'] == 'p']
find(ct, '8f00e5a')['settings']['title'] = ps[0]['html']; find(ct, '3e84537')['settings']['title'] = ps[1]['html']
ct['settings']['_element_id'] = 'contact'

order = [hero, vs, rv, cta, cs, fm, ct]
CIS = json.load(open(f'{D}/heights_shoaib.json')) if os.path.exists(f'{D}/heights_shoaib.json') else {}
for k, s in enumerate(order):
    reid(s)
    css = re.sub(r'/\*mx-cis\*/.*?/\*mx-cis\*/', '', s['settings'].get('custom_css') or '', flags=re.S).strip()
    if str(k) in CIS and k >= 2:
        css = (css + '\n' if css else '') + '/*mx-cis*/@media (max-width:767px){selector{contain-intrinsic-size:auto %dpx}}/*mx-cis*/' % CIS[str(k)]
    s['settings']['custom_css'] = css
    s['settings']['css_classes'] = ' '.join(c for c in (s['settings'].get('css_classes') or '').split() if c != 'mx-no-cv')
json.dump(order, open(f'{D}/out_shoaib.json', 'w'))
print('sections', len(order), '| hero paras', len(paras), '| bio paras', len(bio), '| cis', len(CIS))
