import urllib.request, urllib.parse, json, re
from concurrent.futures import ThreadPoolExecutor

regions = [
    "phoenix","tucson","flagstaff","prescott","mohave","lasvegas","albuquerque",
    "sandiego","inlandempire","losangeles","bakersfield","reno",
]
queries = ["k10", "v10", "square body 4x4", "k15", "k1500", "squarebody"]

def fetch_cl(args):
    sub, q = args
    url = f"https://{sub}.craigslist.org/search/cta?query={urllib.parse.quote(q)}&min_price=20000&max_price=50000&min_auto_year=1967&max_auto_year=1987"
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=20) as r:
            html = r.read().decode("utf-8", errors="ignore")
            items = re.findall(r'<li class="cl-static-search-result" title="([^"]+)".*?<a href="([^"]+)".*?<div class="price">([^<]*)</div>', html, re.S)
            # also capture location if present
            return (sub, q, r.status, len(html), items, None)
    except Exception as e:
        return (sub, q, str(e)[:100], 0, [], str(e)[:100])

tasks = [(sub, q) for sub in regions for q in queries]
results = []
with ThreadPoolExecutor(max_workers=8) as ex:
    for res in ex.map(fetch_cl, tasks):
        results.append(res)

def norm(u):
    u=u.strip().split('?')[0].split('#')[0]
    return re.sub(r'^https?://(www\.)?', '', u.rstrip('/').lower())

seen=set(norm(l) for l in open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") if l.strip())
# craigslist ids
seen_ids=set()
for l in seen:
    m=re.search(r'(\d{9,})', l)
    if m and 'craigslist' in l:
        seen_ids.add(m.group(1))
    # new style ids
    m=re.search(r'/view/d/[^/]+/([A-Za-z0-9]+)', l)
    if m:
        seen_ids.add(m.group(1).lower())

db=json.load(open('/workspace/k10-dashboard/listings.json'))
known_ids=set()
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    blob=json.dumps(l)
    for m in re.finditer(r'craigslist\.org/[^"\s]+', blob):
        known_ids.add(norm(m.group(0)))
        mm=re.search(r'(\d{9,})', m.group(0))
        if mm: known_ids.add(mm.group(1))
        mm=re.search(r'/view/d/[^/]+/([A-Za-z0-9]+)', m.group(0))
        if mm: known_ids.add(mm.group(1).lower())

status_by = {}
errors=[]
all_items={}
for sub, q, status, ln, items, err in results:
    status_by.setdefault(sub, []).append((q, status, ln, len(items)))
    if status != 200:
        errors.append((sub, q, status))
    for title, href, price in items:
        n=norm(href)
        ids=[]
        m=re.search(r'(\d{9,})', href)
        if m: ids.append(m.group(1))
        m=re.search(r'/view/d/[^/]+/([A-Za-z0-9]+)', href)
        if m: ids.append(m.group(1).lower())
        is_seen = n in seen or any(i in seen_ids for i in ids)
        is_known = n in known_ids or any(i in known_ids for i in ids)
        if n not in all_items:
            all_items[n]={"sub":sub,"qs":[q],"title":title,"url":href,"price":price,"seen":is_seen,"known":is_known}
        else:
            all_items[n]["qs"].append(q)

json.dump({"errors":errors,"status":status_by,"items":list(all_items.values())}, open("/workspace/k10-dashboard/dec26/cl_results.json","w"), indent=2)
print("errors", len(errors))
for e in errors:
    print(" ERR", e)
print("status summary")
for sub, rows in status_by.items():
    oks=sum(1 for r in rows if r[1]==200)
    print(f"  {sub}: {oks}/{len(rows)} ok; counts " + ", ".join(f"{q}:{n}" for q,st,ln,n in rows))
print("unique", len(all_items))
for x in sorted(all_items.values(), key=lambda z: (z['seen'], z['sub'])):
    flag = "SEEN" if x["seen"] else ("KNOWN" if x["known"] else "NEW")
    print(f"[{flag}] [{x['sub']}] {x['price']} | {x['title']} | {x['url']} | q={','.join(x['qs'])}")
