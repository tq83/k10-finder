import sys
sys.path.insert(0,"/workspace/k10-dashboard/dec30")
from common import seen as common_seen, norm as common_norm
import urllib.request, urllib.parse, json, re
from concurrent.futures import ThreadPoolExecutor

regions = [
    "phoenix","tucson","flagstaff","prescott","mohave","lasvegas","albuquerque",
    "sandiego","inlandempire","losangeles","bakersfield","reno","yuma","elpaso","sierravista","showlow","orangecounty","slo",
]
queries = ["k10", "v10", "square body 4x4", "squarebody", "k15", "k1500", "chevy 4x4", "gmc 4x4", "chevy pickup","gmc sierra"]

def fetch_cl(args):
    sub, q = args
    url = f"https://{sub}.craigslist.org/search/cta?query={urllib.parse.quote(q)}"
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=25) as r:
            html = r.read().decode("utf-8", errors="ignore")
            items = re.findall(r'<li class="cl-static-search-result" title="([^"]+)".*?<a href="([^"]+)">(.*?)</a>', html, re.S)
            parsed=[]
            for title, href, inner in items:
                pm=re.search(r'<div class="price">([^<]*)</div>', inner)
                lm=re.search(r'<div class="location">\s*([^<]*)', inner)
                parsed.append((title, href, pm.group(1).strip() if pm else '', lm.group(1).strip() if lm else ''))
            return (sub, q, r.status, len(html), parsed)
    except Exception as e:
        return (sub, q, str(e)[:120], 0, [])

tasks=[(sub,q) for sub in regions for q in queries]
results=[]
with ThreadPoolExecutor(max_workers=8) as ex:
    for res in ex.map(fetch_cl, tasks):
        results.append(res)

def norm(u):
    u=u.strip().split('?')[0].split('#')[0]
    return re.sub(r'^https?://(www\.)?', '', u.rstrip('/').lower())

seen_lines=[l.strip() for l in open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") if l.strip()]
seen=set(norm(l) for l in seen_lines)
seen_ids=set()
for l in seen:
    if 'craigslist' not in l: continue
    m=re.search(r'(\d{9,})', l)
    if m: seen_ids.add(m.group(1))
    m=re.search(r'/([A-Za-z0-9]{16,})$', l)
    if m: seen_ids.add(m.group(1).lower())

db=json.load(open('/workspace/k10-dashboard/listings.json'))
known_ids=set()
known_urls=set()
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    blob=json.dumps(l)
    for m in re.finditer(r'https?://[^"\s]*craigslist\.org/[^"\s]+', blob):
        u=norm(m.group(0).rstrip('\\'))
        known_urls.add(u)
        mm=re.search(r'(\d{9,})', u)
        if mm: known_ids.add(mm.group(1))
        mm=re.search(r'/([A-Za-z0-9]{16,})$', u)
        if mm: known_ids.add(mm.group(1).lower())

errors=[]
status_by={}
all_items={}
for sub,q,status,ln,items in results:
    status_by.setdefault(sub, []).append((q,status,len(items)))
    if status!=200:
        errors.append((sub,q,status))
    for title, href, price, loc in items:
        n=norm(href)
        ids=[]
        m=re.search(r'(\d{9,})', href)
        if m: ids.append(m.group(1))
        m=re.search(r'/([A-Za-z0-9]{16,})$', n)
        if m: ids.append(m.group(1).lower())
        is_seen = n in seen or any(i in seen_ids for i in ids)
        is_known = n in known_urls or common_norm(href) in common_seen or any(i in known_ids for i in ids)
        if n not in all_items:
            all_items[n]={"subs":[sub],"qs":[q],"title":title,"url":href,"price":price,"loc":loc,"seen":is_seen,"known":is_known}
        else:
            if sub not in all_items[n]["subs"]: all_items[n]["subs"].append(sub)
            if q not in all_items[n]["qs"]: all_items[n]["qs"].append(q)

json.dump({"errors":errors,"items":list(all_items.values())}, open("/workspace/k10-dashboard/dec30/cl_results.json","w"), indent=2)
print("errors", errors)
for sub, rows in status_by.items():
    oks=sum(1 for r in rows if r[1]==200)
    print(f"{sub}: {oks}/{len(rows)} ok; " + ", ".join(f"{q}:{n}" for q,st,n in rows))
print("unique", len(all_items))

def price_num(p):
    d=re.sub(r'[^0-9]','', p or '')
    return int(d) if d else None

for x in sorted(all_items.values(), key=lambda z: (z['seen'], z['subs'][0], z['title'])):
    flag="SEEN" if x["seen"] else ("KNOWN" if x["known"] else "NEW")
    pn=price_num(x["price"])
    yr=re.search(r'(19\d\d)', x["title"])
    y=int(yr.group(1)) if yr else None
    # keep relevant-ish
    title=x["title"]
    relevant=bool(re.search(r'(?i)k-?10|k-?15|k-?1500|v-?10|v1500|k-?20|square|4x4|4wd|c/k|c-k|pickup|truck|silverado|sierra|scottsdale|cheyenne', title))
    if not relevant and flag!="NEW":
        continue
    print(f"[{flag}] {x['subs']} {x['price']} | {title} | {x['loc']} | {x['url']} | q={','.join(x['qs'])}")
