"""Gentle internal link check (1 request at a time): every page's <a href> and <img src> on marketixdigital.com.au,
reports links/images that return 404 or redirect (301/302), with the pages that contain them.
usage: python3 linkcheck.py <out.csv>"""
import re, sys, time, csv, html, urllib.request, urllib.error
from urllib.parse import urljoin, urlparse
from lv import req
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36'
HOST = 'marketixdigital.com.au'
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
OP = urllib.request.build_opener(NR)
def get(u, method='GET'):
    for i in range(3):
        try:
            r = OP.open(urllib.request.Request(u, method=method, headers={'User-Agent': UA}), timeout=60)
            return r.status, '', (r.read().decode('utf-8', 'replace') if method == 'GET' else '')
        except urllib.error.HTTPError as e:
            if e.code in (502, 503, 504, 508, 520, 522, 524) and i < 2: time.sleep(5); continue
            return e.code, urljoin(u, e.headers.get('Location') or ''), ''
        except Exception as e:
            if i < 2: time.sleep(5); continue
            return 'ERR', str(e)[:60], ''
pages = []
for typ in ('pages', 'posts', 'categories'):
    pg = 1
    while True:
        q = f'wp/v2/{typ}?per_page=100&page={pg}&_fields=link' + ('&status=publish' if typ != 'categories' else '&hide_empty=true')
        try: r = req('GET', q)
        except RuntimeError: break
        pages += [x['link'] for x in r if 'zz-preview' not in x['link']]
        if len(r) < 100: break
        pg += 1
pages = sorted(set(pages)); found = {}; status = {}
for n, p in enumerate(pages, 1):
    st, loc, h = get(p); status[p] = (st, loc)
    if st != 200: continue
    body = h[h.find('<body'):]
    for kind, rx in (('link', r'<a\b[^>]*\bhref="([^"]+)"'), ('image', r'<img\b[^>]*\b(?:src|data-src)="([^"]+)"')):
        for raw in re.findall(rx, body):
            raw = html.unescape(raw)
            if raw.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'data:')): continue
            u = urljoin(p, raw).split('#')[0]
            pu = urlparse(u)
            if pu.netloc not in (HOST, 'www.' + HOST) or '/cdn-cgi/' in pu.path: continue
            found.setdefault((kind, u), set()).add(p)
    time.sleep(0.3)
    if n % 50 == 0: print('crawled', n, '/', len(pages), flush=True)
rows = []
for (kind, u), srcs in sorted(found.items()):
    if u in status: st, loc = status[u]
    else:
        st, loc, _ = get(u, 'HEAD')
        if st in (403, 405): st, loc, _ = get(u, 'GET')
        status[u] = (st, loc); time.sleep(0.2)
    if st != 200: rows.append([kind, u, st, loc, len(srcs), ' | '.join(sorted(srcs)[:5])])
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['type', 'url', 'status', 'redirects_to', 'linked_from_pages', 'example_pages']); w.writerows(rows)
print('pages crawled:', len(pages), '| page statuses not 200:', [(p, s) for p, s in status.items() if p in pages and s[0] != 200])
print('unique internal links/images:', len(found), '| not 200:', len(rows))
for r in rows: print(r[2], r[0], r[1].replace('https://' + HOST, ''), ('-> ' + str(r[3]).replace('https://' + HOST, '')) if r[3] else '', '| on', r[4], 'pages, e.g.', r[5].split(' | ')[0].replace('https://' + HOST, ''))
