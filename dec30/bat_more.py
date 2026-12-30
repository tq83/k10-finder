from common import *
xs=load("bat_all.json")
print("--- other active truck-like")
for x in xs:
 t=html.unescape(x.get("title",""))
 if x.get("active") and re.search(r"\b(k-?10|k-?15|k1500|v-?10|v1500|chevrolet|chevy|gmc|square|pickup)\b",t,re.I):
   y=x.get("year")
   if "Pickup" in t or re.search(r"truck|4×4|4x4",t,re.I):
      print(y,t,x.get("current_bid"),x["url"], "SEEN" if norm(x["url"]) in seen else "")
from bs4 import BeautifulSoup
for fn in sorted(os.listdir(D+"/src")):
 if not fn.startswith("bat_") or fn=="bat_auctions.html":continue
 s=open(D+"/src/"+fn).read()
 print("=====",fn)
 for m in re.finditer(r"var\s+(auctions\w+)\s*=",s):
   print(m.group(1),s[m.end():m.end()+180].replace("\n"," "))
 soup=BeautifulSoup(s,"html.parser")
 for el in soup.select('[class*=active-auctions],[id*=auctions-current],[class*=auctions-current],[class*=current-auctions]'):
   print(el.name,el.get("id"),el.get("class"),re.sub(r"\s+"," ",el.get_text(" ",strip=True))[:1000])
print("--- removed auctions")
for sec in ["listings","removed"]:
 for l in db[sec]:
  if l.get("priceType")=="bid" or l.get("auctionEnd"):
   if sec=="listings" or str(l.get("auctionEnd",""))>="2026-12-26":
     print(sec,l["id"],l.get("title",""),l["year"],l["make"],l["model"],l["price"],l.get("priceType"),l.get("auctionEnd"),l.get("removedReason"),l.get("removedAt"),l["url"])
