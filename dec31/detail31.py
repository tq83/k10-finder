from common import *
from bs4 import BeautifulSoup
import sys

def openit(name,u,limit=5000):
 path=D+"/cands/"+name+".html"
 if os.path.exists(path) and os.path.getsize(path)>1000:
   b=open(path).read(); st="cached"; f=u
 else:
   st,f,b=fetch(u)
   if st==200: open(path,"w").write(b)
 print("\n==========",name,st,f,len(b))
 soup=BeautifulSoup(b,"html.parser")
 print("title:",soup.title.get_text(" ",strip=True) if soup.title else "")
 for sc in soup.find_all("script",type="application/ld+json"):
  try:j=json.loads(sc.string or sc.get_text())
  except:continue
  def clean(o):
   if isinstance(o,dict):return {k:clean(v) for k,v in o.items() if k not in ("image","@context","logo","seller","brand")}
   if isinstance(o,list):return [clean(v) for v in o]
   return o[:limit] if isinstance(o,str) else o
  print("LD",json.dumps(clean(j),ensure_ascii=False)[:limit+1000])
 main=soup.find("main") or soup.body or soup
 for t in main(["script","style","noscript","svg","nav","header","footer"]):t.decompose()
 tx=re.sub(r"\s+"," ",main.get_text(" ",strip=True))
 print(tx[:limit])
 return b

if __name__=="__main__":
 a=sys.argv[1:]
 lim=5000
 if a and a[0].startswith("--limit="):
  lim=int(a.pop(0).split("=")[1])
 for i in range(0,len(a),2):
  openit(a[i],a[i+1],lim)
