"""Find every link whose visible text is exactly "SEO Agency" (case-insensitive) on all published pages/posts/categories.
usage: python3 seoagency_links.py  -> prints per-URL hits and writes seoagency_links.json"""
import re, json, html, urllib.request, concurrent.futures as cf, time
from lv import req, UA
links = []
for typ in ('pages', 'posts', 'categories'):
    pg = 1
    while True:
        q = f'wp/v2/{typ}?per_page=100&page={pg}&_fields=link' + ('&status=publish' if typ != 'categories' else '&hide_empty=true')
        try: r = req('GET', q)
        except RuntimeError: break
        links += [x['link'] for x in r if 'zz-preview' not in x['link']]
        if len(r) < 100: break
        pg += 1
links = sorted(set(links)); ns = int(time.time())
A = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.S | re.I)
def scan(u):
    try:
        h = urllib.request.urlopen(urllib.request.Request(u + ('&' if '?' in u else '?') + f'sl={ns}', headers={'User-Agent': UA}), timeout=90).read().decode('utf-8', 'replace')
    except Exception as e:
        return u, None, str(e)
    hits = []
    for m in A.finditer(h):
        text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))).strip()
        if text.lower() == 'seo agency':
            href = re.search(r'href="([^"]*)"', m.group(1)); cls = re.search(r'class="([^"]*)"', m.group(1))
            # where on the page: header / footer / content
            pos = m.start(); before = h[:pos]
            area = 'header' if before.rfind('elementor-location-header') > before.rfind('</header>') else (
                   'footer' if 'elementor-location-footer' in before else 'content')
            hits.append({'href': href.group(1) if href else '', 'area': area, 'cls': (cls.group(1) if cls else '')[:60]})
    return u, hits, None
out = {}
with cf.ThreadPoolExecutor(3) as ex:
    for u, hits, err in ex.map(scan, links):
        if err: print('ERR', u, err); continue
        if hits: out[u] = hits
print('pages scanned:', len(links), '| pages with an exact "SEO Agency" link:', len(out))
from collections import Counter
c = Counter((h['area'], h['href']) for v in out.values() for h in v)
for (area, href), n in c.most_common(): print(f'  {n:4}x  {area:8} -> {href}')
json.dump(out, open('seoagency_links.json', 'w'), indent=1)
