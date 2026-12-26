import re, json
seen=[l.strip() for l in open('/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt') if l.strip()]
def norm(u):
    u=u.strip().split('?')[0].split('#')[0]
    return re.sub(r'^https?://(www\.)?', '', u.rstrip('/').lower())
seen_n=set(norm(l) for l in seen)
seen_ids=set()
for l in seen:
    if 'hagerty' in l:
        seen_ids.add(l.rstrip('/').split('/')[-1].lower())
db=json.load(open('/workspace/k10-dashboard/listings.json'))
known_ids=set()
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    blob=json.dumps(l)
    for m in re.finditer(r'hagerty\.com/marketplace/(?:auction|classified)/[^"\s]+', blob):
        known_ids.add(m.group(0).rstrip('/').split('/')[-1].lower())

for f in ['hag_k10.html','hag_gmc.html']:
    s=open('/workspace/k10-dashboard/dec26/'+f).read()
    print('====', f)
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', s, re.S)
    print('next', bool(m), 'len', len(m.group(1)) if m else 0)
    links=[]
    for l in re.findall(r'/marketplace/(?:auction|classified)/[^"\'?]+', s):
        if l not in links: links.append(l)
    for l in links:
        hid=l.rstrip('/').split('/')[-1].lower()
        st='SEEN' if hid in seen_ids or norm('https://www.hagerty.com'+l) in seen_n else ('KNOWN' if hid in known_ids else 'NEW')
        print(st, l)
    if m:
        data=json.loads(m.group(1))
        # walk for listing titles
        found=[]
        def walk(o, path=''):
            if isinstance(o, dict):
                keys=set(o)
                if ('title' in keys or 'name' in keys) and any(k in keys for k in ('price','currentBid','askingPrice','listingType','slug')):
                    found.append(o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
        print('candidate objects', len(found))
        for o in found[:30]:
            slim={k:o.get(k) for k in o if k in ('title','name','year','price','currentBid','askingPrice','listingType','status','location','city','state','mileage','slug','id','endDate','auctionEnd','saleType') or 'price' in k.lower() or 'bid' in k.lower()}
            print(json.dumps(slim)[:400])
