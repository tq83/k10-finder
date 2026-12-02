import json,sys,re
from urllib.parse import urlsplit
def norm(u):
    p=urlsplit(u.strip()); return f"{p.netloc.lower().removeprefix('www.')}{p.path.rstrip('/')}".lower()
d=json.load(open('/workspace/k10-dashboard/listings.json'))
K={}
for sec in ('listings','removed','comps'):
    for l in d[sec]:
        if l.get('url'): K[norm(l['url'])]=f"{sec}:{l.get('id','')}"
for line in open('/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt'):
    for u in re.findall(r'https?://\S+',line):
        K.setdefault(norm(u),'seen')
q=sys.argv[1:]
for u in q:
    n=norm(u); hit=K.get(n)
    if not hit:
        # substring id match
        ids=re.findall(r'\d{6,}',u)
        for k,v in K.items():
            if ids and any(i in k for i in ids): hit=f"~{v} ({k})"; break
    print(hit or 'NEW', u)
