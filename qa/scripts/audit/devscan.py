import re, time, urllib.request
from lv import req
UA='Mozilla/5.0 (Windows NT 10.0) Chrome/130'
pages=[]
for typ in ('pages','posts','categories'):
    pg=1
    while True:
        q=f'wp/v2/{typ}?per_page=100&page={pg}&_fields=link'+('&status=publish' if typ!='categories' else '&hide_empty=true')
        try: r=req('GET',q)
        except RuntimeError: break
        pages+=[x['link'] for x in r if 'zz-preview' not in x['link']]
        if len(r)<100: break
        pg+=1
hits={}
for p in sorted(set(pages)):
    try: h=urllib.request.urlopen(urllib.request.Request(p,headers={'User-Agent':UA}),timeout=60).read().decode('utf-8','replace')
    except Exception as e: print('ERR',p,e); continue
    for m in set(re.findall(r'(?:https?:)?//(?:dev|old)\.marketixdigital\.com\.au[^"\'\s)<]*',h)): hits.setdefault(m,set()).add(p)
    time.sleep(0.3)
print('pages',len(set(pages)),'refs',len(hits))
for m,s in sorted(hits.items()): print(m,'|',len(s),'pages e.g.',sorted(s)[0])
