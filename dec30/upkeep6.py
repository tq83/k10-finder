from common import *
from bs4 import BeautifulSoup
by={l["id"]:l for l in db["listings"]}
for i in ["k10-105","k10-344","k10-110","k10-347","k10-28","k10-177","k10-367"]:
 l=by[i];s=open(D+"/pages/"+i+".html").read();t=text(s)
 print("\n====",i,l.get("price"),l["url"])
 print("db",str(l.get("notes",""))[:300],"|",str(l.get("redFlags",""))[:200])
 if i in ("k10-344","k10-110","k10-347"):
  soup=BeautifulSoup(s,"html.parser");h=soup.find("h1")
  ht=h.get_text(" ",strip=True) if h else ""
  j=t.find(ht);print(t[j:j+650])
 else:
  ms=list(re.finditer(r"\$\s?\d[\d,]{3,}|Asking price|Current Bid|Current bid|Sold|SOLD|pending",t))
  seenpos=-1000
  for m in ms:
   if m.start()<seenpos+200:continue
   seenpos=m.start()
   print(t[max(0,m.start()-90):m.start()+150])
   if ms.index(m)>8:break
