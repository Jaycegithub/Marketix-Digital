"""Per page: status, canonical, robots meta, title, H1 count, links to Investment Briefing / Search Intelligence. 1 request at a time."""
import re, json, time, urllib.request, html as H, collections
UA='Mozilla/5.0 (Windows NT 10.0) Chrome/130'
pages=json.load(open('../qa_pages.json')); out=[]
for p in pages:
    try: h=urllib.request.urlopen(urllib.request.Request(p+('&' if '?' in p else '?')+'seoqa=1',headers={'User-Agent':UA}),timeout=60).read().decode('utf-8','replace'); st=200
    except Exception as e: out.append({'url':p,'status':str(e)[:40]}); continue
    head=h[:h.find('</head>')]
    can=re.search(r'<link rel="canonical" href="([^"]*)"',head); rob=re.search(r'<meta name="robots" content="([^"]*)"',head)
    body=h[h.find('<body'):]
    ib=len(re.findall(r'href="[^"]*/request-an-investment-briefing/?"',body)); si=len(re.findall(r'href="[^"]*/search-intelligence-and-advisory/?"',body))
    out.append({'url':p,'status':st,'canonical':can.group(1) if can else '','robots':rob.group(1) if rob else '','canon_ok':bool(can) and can.group(1).rstrip('/')==p.rstrip('/'),'ib_links':ib,'si_links':si,'gsc':'google-site-verification' in head})
    time.sleep(0.3)
json.dump(out,open('../seocheck.json','w'),indent=0)
bad=[o for o in out if not o.get('canon_ok')]; noidx=[(o['url'],o['robots']) for o in out if 'noindex' in o.get('robots','')]
print('pages',len(out),'canonical mismatch',[(o['url'],o.get('canonical')) for o in bad]); print('noindex',noidx)
print('pages w/o IB link',[o['url'] for o in out if not o.get('ib_links')]); print('total IB links',sum(o.get('ib_links',0) for o in out),'SI links',sum(o.get('si_links',0) for o in out),'pages with SI',sum(1 for o in out if o.get('si_links')))
print('gsc tag on all',all(o.get('gsc') for o in out if o.get('status')==200))
