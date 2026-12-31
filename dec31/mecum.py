from common import *
from bs4 import BeautifulSoup

ls=[l for l in db["listings"] if "mecum.com" in l["url"]]
def run(l):
 p=D+"/pages/"+l["id"]+".html"
 if os.path.exists(p) and os.path.getsize(p)>10000:
   return l,200,l["url"],open(p).read()
 st,f,b=fetch(l["url"],timeout=20)
 open(p,"w").write(b)
 return l,st,f,b

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 res=list(ex.map(run,ls))
out=[]
for l,st,f,b in res:
 t=text(b) if st==200 else ""
 soup=BeautifulSoup(b,"html.parser")
 title=soup.title.get_text(" ",strip=True) if soup.title else ""
 out.append(dict(id=l["id"],url=l["url"],status=st,finalUrl=f,title=title))
 ms=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,70}(?:Current Bid|High Bid|Bid\s*:|Sold for|SOLD|Lot\s+[A-Z]?\d|Bid Now|Auction Date|Run Date|No Reserve|Reserve|January\s+\d+).{0,100}",t,re.I)))[:6]
 print(l["id"],st,"old",l.get("price"),l.get("priceType"),l.get("auctionEnd"),"|",title[:100],"|",ms if ms else t[:200])
save("upkeep_mecum.json",out)

print("=== recently removed auctions")
for l in db["removed"]:
 if l.get("priceType")=="bid" or l.get("auctionEnd"):
  if str(l.get("removedAt",""))>="2026-12-27":
   print(l.get("id"),l.get("year"),l.get("make"),l.get("model"),l.get("lastPrice",l.get("price")),l.get("removedAt"),l.get("reason"),l.get("url"))
