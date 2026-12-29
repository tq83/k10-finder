from parse_dealers import *
import glob

prev=json.load(open("/workspace/k10-runs/dec28/dealer_scan.json"))
src=load("sources.json")
print("saved yesterday search samples:")
for fn,v in src.items():
 if fn.startswith(("s_classiccardeals_k10_p1","s_streetside_k10_p1","pg_streetside_2","pg_unique_2")):
  print(fn,v)

# Try a few single plain requests sequentially to see if pagination/search is accessible now.
tests=[
"https://www.streetsideclassics.com/vehicles?page=2",
"https://www.uniqueclassiccars.com/vehicles?page=2",
]
for u in tests:
 st,f,b=fetch(u)
 print("retry",st,len(b),u,b[:120].replace("\n"," "))

# Compare current first-page inventory against yesterday's saved dealer data
seenprev={norm(row[2]) for rows in prev.values() for row in rows}
print("yesterday dealer rows",sum(len(v) for v in prev.values()))

# Extract all vehicles from yesterday's saved active inventory pages for streetside/ccd/etc.
cur={}
for fn,v in src.items():
 if v["status"]==200 and fn in ["grauto_inv.html","fastlane_inv.html","unique_inv.html","vanguard_inv.html","volo_inv.html","streetside_inv.html","ccd_inv.html","worldwide.html"]:
  s=open(D+"/src/"+fn).read()
  soup=BeautifulSoup(s,"html.parser")
  n=0
  for a in soup.find_all("a",href=True):
   u=urljoin(v["final"],a["href"])
   if re.search(r"/(?:vehicles|inventory)/[^/]+/[^/]+",u):
    cur.setdefault(norm(u),(fn,u))
  print(fn,"inventory links",sum(1 for x in cur.values() if x[0]==fn))
