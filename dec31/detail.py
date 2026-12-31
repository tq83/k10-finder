from common import *
from bs4 import BeautifulSoup
import sys

def show(path,limit=3500):
 body=open(path).read()
 soup=BeautifulSoup(body,"html.parser")
 print("TITLE:",soup.title.get_text(" ",strip=True) if soup.title else "")
 h1=soup.find("h1")
 if h1: print("H1:",h1.get_text(" ",strip=True))
 pb=soup.select_one("#postingbody")
 if pb:
   print("ATTRS:"," | ".join(a.get_text(" ",strip=True) for a in soup.select(".attrgroup .attr,.attrgroup span")))
   print("PRICE:", ", ".join(a.get_text(" ",strip=True) for a in soup.select(".price")))
   print("BODY:",re.sub(r"\s+"," ",pb.get_text(" ",strip=True))[:limit])
   mp=soup.select_one("#map")
   if mp: print("MAP:",mp.attrs)
   for a in soup.select(".postinginfos,.postinginfo"):
      print(re.sub(r"\s+"," ",a.get_text(" ",strip=True)))
   return
 lds=[]
 for sc in soup.find_all("script",type="application/ld+json"):
  try:
   j=json.loads(sc.string or sc.get_text())
   lds.append(j)
  except Exception: pass
 def walk(o):
  if isinstance(o,list):
   for x in o: walk(x)
  elif isinstance(o,dict):
   typ=str(o.get("@type",""))
   if re.search(r"Car|Vehicle|Product|Automobile",typ):
    z={k:v for k,v in o.items() if k not in ("image","@context","brand","manufacturer","logo","seller")}
    print("LD:",json.dumps(z,ensure_ascii=False)[:limit])
   if "@graph" in o: walk(o["@graph"])
 walk(lds)
 for el in soup(["script","style","noscript","svg","nav","header","footer"]): el.decompose()
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 idx=0
 if h1:
  ht=h1.get_text(" ",strip=True)
  positions=[m.start() for m in re.finditer(re.escape(ht),t)]
  if positions: idx=positions[0]
 print("TEXT:",t[idx:idx+limit])

if __name__=="__main__":
 lim=3000
 for p in sys.argv[1:]:
  if not os.path.isabs(p):
   p=D+"/cands/"+p+".html"
  print("\n==========",p)
  show(p,lim)
