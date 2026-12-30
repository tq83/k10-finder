from common import *
from bs4 import BeautifulSoup
for l in db["listings"]:
 p=D+"/pages/"+l["id"]+".html"
 if not os.path.exists(p):continue
 host=urlparse(l["url"]).hostname.removeprefix("www.")
 if host not in ("classiccardeals.com","grautogallery.com","streetsideclassics.com","davisautosales.com","davis4x4.com","sparkysmachines.com","fourbieexchange.com"):continue
 s=open(p).read();soup=BeautifulSoup(s,"html.parser")
 for el in soup(["script","style","noscript","svg"]):el.decompose()
 h=soup.find("h1")
 # elements with exact status labels
 labels=[]
 for el in soup.find_all(string=re.compile(r"^\s*(?:pending sale|sale pending|pending|sold|coming soon|this vehicle has sold|vehicle not found)\s*$",re.I)):
   par=el.parent
   ctx=par
   for _ in range(3):
    if ctx.parent and len(ctx.get_text(" ",strip=True))<100:ctx=ctx.parent
   labels.append(re.sub(r"\s+"," ",ctx.get_text(" ",strip=True))[:240])
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 if host=="classiccardeals.com" and h:
   ht=h.get_text(" ",strip=True);j=t.find(ht)
   k=t.find("Stock #",j)
   pre=t[max(0,j-180):j]
   if re.search("pending|sold|coming",pre,re.I):print(l["id"],"before h1",pre)
 if host in ("grautogallery.com","streetsideclassics.com","davisautosales.com","sparkysmachines.com","davis4x4.com"):
   ht=h.get_text(" ",strip=True) if h else ""
   j=t.find(ht,0) if ht else 0
   ds=list(dict.fromkeys(re.findall(r"\$\s?[\d,]{5,}",t)))[:5]
   print(l["id"],host,l.get("price"),"title:",soup.title.get_text(" ",strip=True)[:100] if soup.title else "",ds,"labels",labels[:3])
 elif labels:
   print(l["id"],host,"labels",labels[:4])
