from common import *
cl=load("cl_results.json")
prev=json.load(open("/workspace/k10-dashboard/dec30/cl_results.json"))
pset={norm(x["url"]) for x in prev["items"]}
print("prev",len(prev["items"]),"now",len(cl["items"]),"seen",sum(x["seen"] for x in cl["items"]),"known",sum(x["known"] for x in cl["items"]))
grep=Counter()
for x in cl["items"]:
 t=html.unescape(x["title"])
 fresh=norm(x["url"]) not in pset
 if fresh: grep[0]+=1
 if x["seen"] or x["known"]:continue
 yr=re.search(r"\b(19\d\d)\b",t)
 y=int(yr.group(1)) if yr else None
 direct=any(q in ("k10","k15","k1500","square body 4x4","squarebody","v10") for q in x["qs"])
 target=(y is not None and 1967<=y<=1987)
 gm=re.search(r"chev|gmc|silverado|sierra|k-?10|k-?15|k1500|v-?10|c10",t,re.I)
 if fresh or (target and gm) or (direct and gm and not y):
   if re.search(r"\b(199\d|20[0-2]\d)\b",t) and not target:continue
   print("FRESH" if fresh else "old",x["subs"][0],x["price"],"|",t,"|",x["loc"],"|",x["url"].replace("https://www.craigslist.org/view/d/",""),"|",",".join(x["qs"]))
print("all fresh",grep[0])
