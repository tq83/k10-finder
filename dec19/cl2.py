import urllib.request, urllib.parse, json, re
from concurrent.futures import ThreadPoolExecutor
regions=["phoenix","tucson","flagstaff","prescott","mohave","yuma","sierravista","lasvegas","albuquerque","elpaso","losangeles","inlandempire","sandiego","orangecounty","bakersfield","denver","cosprings","saltlakecity"]
queries=["k10","k-10","k15","k1500","v10","k20","chevy 4x4","square body","gmc sierra 4x4"]
def norm(u): return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())
seen=set(norm(l) for l in open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") if l.strip())
db=json.load(open('/workspace/k10-dashboard/listings.json'))
known={}
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    if l.get('url'): known[norm(l['url'])]=sec+':'+str(l.get('id'))
def fetch(a):
  sub,q=a
  url=f"https://{sub}.craigslist.org/search/cta?query={urllib.parse.quote(q)}&min_price=8000&max_price=65000&min_auto_year=1967&max_auto_year=1987"
  try:
    r=urllib.request.urlopen(urllib.request.Request(url),timeout=20); h=r.read().decode('utf8','ignore')
    items=re.findall(r'<li class="cl-static-search-result" title="([^"]+)">\s*<a href="([^"]+)".*?<div class="price">([^<]*)</div>(?:\s*<div class="location">([^<]*)</div>)?', h, re.S)
    return sub,q,r.status,r.geturl(),items
  except Exception as e:
    return sub,q,str(e),'',[]
tasks=[(s,q) for s in regions for q in queries]
allit={}; errs=[]; statuses={}
with ThreadPoolExecutor(max_workers=8) as ex:
  for sub,q,st,fu,items in ex.map(fetch,tasks):
    statuses[str(st)]=statuses.get(str(st),0)+1
    if st!=200: errs.append((sub,q,st))
    for t,href,p,loc in items:
      n=norm(href)
      allit.setdefault(n,{"sub":sub,"title":t,"url":href,"price":p.strip(),"loc":loc.strip(),"seen":n in seen,"known":known.get(n)})
print("statuses",statuses,"errors",errs[:10])
print("unique",len(allit))
json.dump(list(allit.values()),open('cl2_results.json','w'),indent=1)
for x in sorted(allit.values(), key=lambda x:(x['seen'] or bool(x['known']), x['sub'])):
  tag='SEEN' if x['seen'] else ('KNOWN '+x['known'] if x['known'] else 'NEW')
  print(f"[{tag}] {x['sub']:12s} {x['price']:>8s} | {x['title']} | {x['loc']} | {x['url']}")
