"""Post-launch migration audit (read-only).
usage: python3 audit_post.py <out_dir>
Writes: old-url-treatment.csv, live-wordpress-urls.csv, broken-links.csv, broken-images.csv, insights-check.csv, summary.json"""
import csv, json, re, sys, os, time, html, urllib.request, urllib.error, concurrent.futures as cf
from urllib.parse import urljoin, urlparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lv import req
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
QA = '/home/user/Marketix-Digital/qa'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36'
HOST = 'marketixdigital.com.au'
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
OP = urllib.request.build_opener(NR)

def fetch(url, method='GET', tries=3):
    """single hop: (status, location, body)"""
    for i in range(tries):
        try:
            r = OP.open(urllib.request.Request(url, method=method, headers={'User-Agent': UA}), timeout=60)
            return r.status, '', (r.read().decode('utf-8', 'replace') if method == 'GET' else '')
        except urllib.error.HTTPError as e:
            if e.code in (502, 503, 504, 508, 520, 522) and i < tries - 1: time.sleep(4 * (i + 1)); continue
            return e.code, urljoin(url, e.headers.get('Location', '') or ''), ''
        except Exception as e:
            if i < tries - 1: time.sleep(4 * (i + 1)); continue
            return 'ERR', str(e)[:60], ''

def chain(url, method='HEAD'):
    hops = []; u = url
    for _ in range(6):
        st, loc, _b = fetch(u, method)
        if st == 405 and method == 'HEAD': st, loc, _b = fetch(u, 'GET')
        hops.append((st, u))
        if st in (301, 302, 303, 307, 308) and loc: u = loc; continue
        break
    return hops

# ---------- A. every old MotoCMS URL -> treatment on the live site
old = []
for f, col in (('live-motocms-urls.csv', 'url'), ('url-comparison.csv', 'live_url')):
    for r in csv.DictReader(open(f'{QA}/{f}')): old.append(r[col].strip())
old = sorted(set(u for u in old if urlparse(u).netloc.endswith(HOST)))
def treat(u):
    h = chain(u)
    first, last = h[0][0], h[-1][0]; final = h[-1][1]
    if first == 200: t = 'Unchanged (200)'
    elif first in (301, 308) and last == 200: t = 'Moved – 301 to new URL' if 'old.' not in urlparse(final).netloc else 'Kept on old-site copy (301)'
    elif first in (302, 307) and last == 200: t = 'Awaiting migration – temporary 302' if 'old.' not in urlparse(final).netloc else 'Kept on old-site copy (302)'
    elif last in (404, 410): t = 'Removed – %s' % last
    else: t = 'Check – %s' % '→'.join(str(x[0]) for x in h)
    return {'old_url': u, 'first_status': first, 'hops': len(h) - 1, 'final_status': last, 'final_url': final, 'treatment': t}
with cf.ThreadPoolExecutor(3) as ex: A = list(ex.map(treat, old))
with open(f'{OUT}/old-url-treatment.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, A[0].keys()); w.writeheader(); w.writerows(A)
print('A old URLs:', len(A))

# ---------- B. crawl the live WordPress site
urls = []
for typ in ('pages', 'posts', 'categories'):
    pg = 1
    while True:
        q = f'wp/v2/{typ}?per_page=100&page={pg}&_fields=link' + ('&status=publish' if typ != 'categories' else '&hide_empty=true')
        try: r = req('GET', q)
        except RuntimeError: break
        urls += [x['link'] for x in r if 'zz-preview' not in x['link']]
        if len(r) < 100: break
        pg += 1
st, _, smx = fetch(f'https://{HOST}/sitemap_index.xml')
sitemap_urls = set()
for sm in re.findall(r'<loc>([^<]+)</loc>', smx):
    _, _, b = fetch(sm); sitemap_urls |= set(re.findall(r'<loc>([^<]+)</loc>', b))
sitemap_pages = {u for u in sitemap_urls if not re.search(r'\.(png|jpe?g|webp|svg|gif|pdf)$', u)}
urls = sorted(set(urls) | sitemap_pages)
def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
def crawl(u):
    stt, loc, h = fetch(u + ('&' if '?' in u else '?') + 'au=1')
    row = {'url': u, 'status': stt, 'in_sitemap': u in sitemap_pages}
    if stt != 200: return row, set(), set()
    head = h[:h.find('</head>')] if '</head>' in h else h
    t = re.search(r'<title>(.*?)</title>', head, re.S); d = re.search(r'<meta name="description" content="([^"]*)"', head)
    c = re.search(r'<link rel="canonical" href="([^"]*)"', head); rb = re.search(r'<meta name="robots" content="([^"]*)"', head)
    h1s = [text(x) for x in re.findall(r'<h1\b[^>]*>(.*?)</h1>', h, re.S)]
    body = h[h.find('<body'):]
    links = {urljoin(u, x).split('#')[0] for x in re.findall(r'<a\b[^>]*href="([^"#][^"]*)"', body)}
    links = {x for x in links if urlparse(x).netloc == HOST and not x.startswith('mailto')}
    imgs = {urljoin(u, x) for x in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', body) if not x.startswith('data:')}
    imgs |= {urljoin(u, x) for x in re.findall(r'<img\b[^>]*data-src="([^"]+)"', body)}
    row.update({'title': html.unescape(t.group(1).strip()) if t else '', 'meta_description': html.unescape(d.group(1)) if d else '',
                'canonical': c.group(1) if c else '', 'robots': rb.group(1) if rb else '', 'h1_count': len(h1s), 'h1': ' | '.join(h1s)[:150],
                'internal_links': len(links), 'images': len(imgs), 'breadcrumb': 'rank-math-breadcrumb' in body or 'BreadcrumbList' in h})
    return row, links, imgs
B = []; all_links = {}; all_imgs = {}
with cf.ThreadPoolExecutor(3) as ex:
    for row, links, imgs in ex.map(crawl, urls):
        B.append(row)
        for l in links: all_links.setdefault(l, set()).add(row['url'])
        for i in imgs: all_imgs.setdefault(i, set()).add(row['url'])
with open(f'{OUT}/live-wordpress-urls.csv', 'w', newline='') as fh:
    keys = ['url', 'status', 'in_sitemap', 'title', 'meta_description', 'h1_count', 'h1', 'canonical', 'robots', 'internal_links', 'images', 'breadcrumb']
    w = csv.DictWriter(fh, keys, extrasaction='ignore'); w.writeheader(); w.writerows(B)
print('B pages crawled:', len(B), '| unique internal links:', len(all_links), '| unique images:', len(all_imgs))

# ---------- C. internal links + images
def lk(u):
    h = chain(u); return u, h[0][0], h[-1][0], h[-1][1], len(h) - 1
crawled = {r['url'] for r in B if r['status'] == 200}
todo = [u for u in all_links if u not in crawled]
with cf.ThreadPoolExecutor(3) as ex: L = list(ex.map(lk, todo))
L += [(u, 200, 200, u, 0) for u in all_links if u in crawled]
bad_links = [x for x in L if x[2] != 200 or (x[1] in (302, 307) and 'wp-admin' not in x[0])]
with open(f'{OUT}/internal-links-not-direct-200.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['link', 'first_status', 'final_status', 'final_url', 'hops', 'found_on_pages', 'example_page'])
    for u, a, b_, f, n in sorted(L, key=lambda x: str(x[1])):
        if a != 200: w.writerow([u, a, b_, f, n, len(all_links[u]), sorted(all_links[u])[0]])
def im(u):
    st, loc, _ = fetch(u, 'HEAD')
    if st in (403, 405): st, loc, _ = fetch(u, 'GET')
    return u, st
with cf.ThreadPoolExecutor(4) as ex: I = list(ex.map(im, all_imgs))
bad_imgs = [(u, s) for u, s in I if s != 200]
with open(f'{OUT}/broken-images.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['image', 'status', 'found_on_pages', 'example_page'])
    for u, s in bad_imgs: w.writerow([u, s, len(all_imgs[u]), sorted(all_imgs[u])[0]])

# ---------- D. Insights articles
posts = []; pg = 1
while True:
    r = req('GET', f'wp/v2/posts?per_page=100&page={pg}&status=publish&_fields=id,slug,link,title')
    posts += r
    if len(r) < 100: break
    pg += 1
brow = {r['url']: r for r in B}
D = []
for p in posts:
    link = p['link']; b = brow.get(link, {})
    bh = chain(f'https://{HOST}/blog/{p["slug"]}/')
    D.append({'title': html.unescape(p['title']['rendered']), 'url': link, 'url_pattern_ok': bool(re.match(rf'https://{HOST}/insights/[^/]+/$', link)),
              'status': b.get('status'), 'in_sitemap': link in sitemap_pages, 'h1_count': b.get('h1_count'),
              'old_blog_url_redirects_to': bh[-1][1] if bh[-1][0] == 200 else f'{bh[-1][0]} {bh[-1][1]}'})
with open(f'{OUT}/insights-check.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, D[0].keys()); w.writeheader(); w.writerows(D)

from collections import Counter
S = {'old_urls': len(A), 'old_treatment': Counter(x['treatment'].split(' –')[0] if '–' in x['treatment'] else x['treatment'] for x in A),
     'old_treatment_detail': Counter(x['treatment'] for x in A),
     'old_multi_hop': sum(1 for x in A if x['hops'] > 1),
     'live_pages': len(B), 'live_status': Counter(str(r['status']) for r in B),
     'missing_title': sum(1 for r in B if r['status'] == 200 and not r.get('title')),
     'missing_meta': [r['url'] for r in B if r['status'] == 200 and not r.get('meta_description') and 'noindex' not in r.get('robots', '')],
     'h1_not_1': [(r['url'], r.get('h1_count')) for r in B if r['status'] == 200 and r.get('h1_count') != 1],
     'not_in_sitemap_indexable': [r['url'] for r in B if r['status'] == 200 and not r['in_sitemap'] and 'noindex' not in r.get('robots', '')],
     'canonical_mismatch': [(r['url'], r.get('canonical')) for r in B if r['status'] == 200 and r.get('canonical') and r['canonical'].rstrip('/') != r['url'].rstrip('/') and '/page/' not in r['url']],
     'breadcrumb_pages': sum(1 for r in B if r.get('breadcrumb')),
     'internal_links': len(L), 'links_not_200': Counter(str(x[1]) for x in L if x[1] != 200), 'links_broken': [(x[0], x[2], sorted(all_links[x[0]])[0]) for x in L if x[2] != 200],
     'links_302': [(x[0], x[3]) for x in L if x[1] in (302, 307)],
     'images': len(I), 'images_broken': bad_imgs,
     'posts': len(posts), 'posts_ok': sum(1 for d in D if d['status'] == 200 and d['url_pattern_ok'] and d['in_sitemap']),
     'posts_problems': [d for d in D if not (d['status'] == 200 and d['url_pattern_ok'] and d['in_sitemap'])],
     'blog_redirects_ok': sum(1 for d in D if d['old_blog_url_redirects_to'] == d['url'])}
json.dump(S, open(f'{OUT}/summary.json', 'w'), indent=1, default=list)
print(json.dumps(S, indent=1, default=list)[:6000])
