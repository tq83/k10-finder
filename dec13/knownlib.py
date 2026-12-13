import json,re
from urllib.parse import urlsplit
def norm(u):
    p=urlsplit(u.strip()); return f"{p.netloc.lower().removeprefix('www.')}{p.path.rstrip('/')}".lower()
K=set()
d=json.load(open('/workspace/k10-dashboard/listings.json'))
for sec in ('listings','removed','comps'):
    for l in d[sec]:
        if l.get('url'): K.add(norm(l['url']))
for line in open('/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt'):
    for u in re.findall(r'https?://\S+',line): K.add(norm(u))
# craigslist: also match by post id
CLIDS={re.search(r'/([A-Za-z0-9_-]{15,}|\d{10})(?:\.html)?$',k).group(1) for k in K if 'craigslist' in k and re.search(r'/([A-Za-z0-9_-]{15,}|\d{10})(?:\.html)?$',k)}
