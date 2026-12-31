from common import *
data=load("upkeep_raw.json")
raw={r["id"]:r for r in data}
for l in db["listings"]:
 r=raw.get(l["id"])
 if not r or r["status"]!=200 or l.get("priceType")=="bid" or l.get("auctionEnd"):
   print(json.dumps([l["id"],r["status"] if r else "skip",l.get("price"),l.get("priceType"),l.get("auctionEnd"),l["url"]]))
