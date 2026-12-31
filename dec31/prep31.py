from common import *
from bs4 import BeautifulSoup
s=open(D+"/cands/cl_gillette.html").read()
imgs=list(dict.fromkeys(re.findall(r'https://images\.craigslist\.org/[\w.\-]+',s)))
print("images",len(imgs))
for u in imgs:print(u)
print("=== asking")
for l in db["listings"]:
 if l.get("year") in (1973,1974,1975,1976) and l.get("model") in ("K10","K15","K1500") and l.get("priceType")=="ask":
  print(l["id"],l["year"],l["make"],l["model"],l.get("trim"),l.get("price"),l.get("location"),l.get("engine"),l.get("transmission"))
print("=== recent bat sold")
for x in load("bat_all.json"):
 if not x.get("active") and re.search(r"(k-?10|k-?15|k1500)",html.unescape(x["title"]),re.I):
  print(html.unescape(x["title"]),x.get("current_bid"),x.get("sold_text"),x["url"])
for l in db["listings"]:
 if l["id"] in ("k10-382","k10-388","k10-415","k10-385"):
  print("==",l["id"],{k:l.get(k) for k in ["year","make","model","trim","price","valueRating","valueReason","priceType","auctionEnd"]})
  print("notes:",str(l.get("notes"))[-300:])
  print("flags:",l.get("redFlags"))
