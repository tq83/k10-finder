from common import *
prev=json.load(open("/workspace/k10-dashboard/dec30/cc_candidates.json"))
for i,x in load("cc_candidates.json").items():
 if x["known"]:continue
 u=x["url"]
 if not re.search(r"/19(?:6[7-9]|7d|8[0-7])-(chevrolet|gmc|chevy)",u):continue
 if re.search(r"corvette|camaro|bel-air|impala|chevelle|nova",u):continue
 print(i,"old" if i in prev else "FRESH",u.split('/view/')[1],"|",html.unescape(x["text"])[:260])
print("==== BAT")
from datetime import datetime,timezone,timedelta
az=timezone(timedelta(hours=-7))
for x in load("bat_all.json"):
 t=html.unescape(x.get("title",""))
 b=t+" "+x["url"]
 if not re.search(r"chevrolet|chevy|gmc",b,re.I):continue
 if re.search(r"corvette|camaro|chevelle|impala|nova|bel air|blazer|suburban|jimmy|el camino|c10|c-10|monte carlo",t,re.I):continue
 if x.get("active") or str(x.get("year","")).startswith("19"):
  dt=x.get("timestamp_end")
  end=datetime.fromtimestamp(dt,az).isoformat() if dt and str(dt).isdigit() else dt
  if x.get("active") or (end and end>="2026-12-27"):
   print("SEEN" if norm(x["url"]) in seen else "NEW",x.get("active"),x.get("year"),t,"|",x.get("current_bid"),x.get("sold_text",""),"|",end,"|",x.get("country"),"|",x["url"])
print("tracked auctions")
for l in db["listings"]:
 if l.get("priceType")=="bid" or l.get("auctionEnd") or "bringatrailer" in l["url"]:
  if "barrett-jackson" not in l["url"]:
   print(l["id"],l.get("price"),l.get("auctionEnd"),l["url"])
print(Counter(urlparse(l["url"]).hostname for l in db["listings"]))
