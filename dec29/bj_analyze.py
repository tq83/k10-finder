from common import *
idx=load("bj_index.json")+load("bj_retry.json")
allb={str(x["item_id"]):x for x in idx}
rel=load("bj_relevant.json")
save("bj_index.json",list(allb.values()))
print("unique",len(allb),"relevant",len(rel))
prev=json.load(open("/workspace/k10-runs/dec28/bj_merged.json"))
if isinstance(prev,dict):
 print("prev dict",list(prev)[:5])
 prev=list(prev.values()) if not isinstance(next(iter(prev.values()),None),list) else next(iter(prev.values()))
previds=set()
for x in prev:
 if isinstance(x,dict):
  a=x.get("attributes",x)
  if isinstance(a,dict): previds.add(str(a.get("item_id")))
print("prev",len(previds))
knownblob="\n".join(seen_lines)+"\n"+json.dumps(db)
cands=[]
for a in rel:
 title=f'{a.get("title","")} {a.get("model","")} {a.get("style","")}'
 desc=f'{a.get("short_description","")} {a.get("full_description","")}'
 u=f'https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/{a["slug"]}'
 known=norm(u) in seen or str(a["item_id"]) in knownblob
 if known: continue
 if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el camino|nova|impala|monte carlo|malibu|s-10|s10|\bvan\b|corvair|carryall",title,re.I):continue
 k=re.search(r"\b(k-?10|k-?15|k-?1500|v-?10|v-?1500)\b",title,re.I)
 four=re.search(r"4x4|4×4|4wd|four[- ]wheel[- ]drive|4-wheel|transfer case",title+" "+desc,re.I)
 if not(k or four):continue
 print("---", "prev" if str(a["item_id"]) in previds else "FRESH",a["item_id"],a["title"],"|",a.get("model"),a.get("style"),"| price",a.get("price"),"sold",a.get("is_sold"),"cancel",a.get("is_canceled"),"|",a.get("vin"),a.get("exterior_color"))
 print("   ",html.unescape(re.sub("<[^>]+>"," ",str(a.get("short_description") or a.get("full_description") or "")))[:450])
 cands.append(a)
save("bj_candidates.json",cands)
print("=== tracked missing/changed")
for l in db["listings"]:
 if "barrett-jackson.com" not in l["url"]:continue
 m=re.search(r"-(\d+)/?$",l["url"])
 i=m.group(1) if m else ""
 b=allb.get(i)
 if not b: print("MISSING",l["id"],l["url"])
 elif b["is_sold"] or b["is_canceled"] or str(b["price"]) not in ("0","", "None") or (b.get("run_datetime") and not l.get("auctionEnd")):
   print("CHECK",l["id"],l.get("price"),l.get("auctionEnd"),b)
print("tracked bj",sum("barrett-jackson.com" in l["url"] for l in db["listings"]))
