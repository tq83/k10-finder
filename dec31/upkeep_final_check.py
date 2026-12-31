from common import *
from bs4 import BeautifulSoup
res=load("upkeep_raw.json")
by={l["id"]:l for l in db["listings"]}

for r in res:
 if r["status"]!=200:continue
 l=by[r["id"]]
 s=open(D+"/pages/"+r["id"]+".html").read()
 soup=BeautifulSoup(s,"html.parser")
 for el in soup(["script","style","noscript","svg","nav","header","footer"]):el.decompose()
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 h=soup.find("h1")
 ht=h.get_text(" ",strip=True) if h else ""
 idx=t.find(ht) if ht else 0
 # skip title occurrence
 idx2=t.find(ht,idx+len(ht)) if ht else -1
 seg=t[max(0,idx):max(0,idx)+700]
 ms=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,45}(?:\bSOLD\b|This Vehicle Has Sold|Vehicle Not Found|no longer available|Sale Pending|SALE PENDING|Coming Soon|COMING SOON).{0,45}",seg)))
 if ms or r["host"].endswith("craigslist.org"):
   print(r["id"],r["host"],"|",ht[:100],"|",ms)

print("--- sold status structured")
for r in res:
 if any("Sold" in a or "OutOfStock" in a for a in r["avail"]):
   print(r["id"],r["avail"])

print("--- cl tracked price comparison")
cl=load("cl_results.json")
for x in cl["items"]:
 for l in db["listings"]:
  if norm(x["url"])==norm(l["url"]):
   p=re.sub(r"[^0-9]","",x["price"])
   if p and l.get("price") and int(p)!=l["price"]:
      print("CL change",l["id"],l["price"],p,l["url"])

print("--- ended auctions recently removed")
for l in db["removed"][-40:]:
 if l.get("priceType")=="bid":
   print(l.get("id"),l.get("year"),l.get("make"),l.get("model"),l.get("auctionEnd"),{k:v for k,v in l.items() if "remov" in k.lower() or k=="reason"},l["url"])
