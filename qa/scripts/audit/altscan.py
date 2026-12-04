"""Find <img> on every page whose alt is empty/missing but whose media-library item has alt text. 1 request at a time.
usage: python3 altscan.py [fresh]   (fresh = add a cache-busting query so WP-Optimize's cached HTML is bypassed)"""
import re, json, sys, time, html, urllib.request, collections
UA='Mozilla/5.0 (Windows NT 10.0) Chrome/130'
media=json.load(open('../media_all.json')); pages=json.load(open('../qa_pages.json'))
def base(u): return re.sub(r'-(\d+x\d+|scaled)(?=\.\w+$)','',u.split('?')[0])
lib={base(m['source_url']):m for m in media}
miss=collections.defaultdict(set); stat=collections.Counter()
for p in pages:
    u=p+('?altqa=%d'%time.time() if 'fresh' in sys.argv else '')
    try: h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).read().decode('utf-8','replace')
    except Exception as e: print('ERR',p,e); continue
    for tag in re.findall(r'<img\b[^>]*>',h[h.find('<body'):]):
        src=re.search(r'\b(?:data-src|src)="([^"]+)"',tag); 
        if not src or src.group(1).startswith('data:'): continue
        alt=re.search(r'\balt="([^"]*)"',tag); a=html.unescape(alt.group(1)).strip() if alt else None
        m=lib.get(base(html.unescape(src.group(1))))
        stat['img']+=1
        if m and m['alt_text'] and a!=m['alt_text'].strip() and not ('mismatch' not in sys.argv and a):
            cls=re.search(r'class="([^"]*)"',tag)
            miss[(m['id'],m['alt_text'][:40],(cls.group(1) if cls else '')[:50])].add(p.replace('https://marketixdigital.com.au',''))
    time.sleep(0.3)
print(stat,'| images with library alt but empty on page:',len(miss))
for k,v in sorted(miss.items(),key=lambda x:-len(x[1])): print(k,len(v),sorted(v)[:3])
json.dump({str(k):sorted(v) for k,v in miss.items()},open('../altscan.json','w'),indent=0)
