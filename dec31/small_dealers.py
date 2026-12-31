from common import *
from bs4 import BeautifulSoup
import sys
for fn in sys.argv[1:]:
 s=open(D+"/src/"+fn).read()
 soup=BeautifulSoup(s,"html.parser")
 print("\n==========",fn)
 for el in soup(["script","style","noscript","svg","nav","header","footer"]):el.decompose()
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 # print segments around vintage chevy/gmc
 spans=[]
 for m in re.finditer(r"19(?:6[7-9]|7\d|8[0-7])\s*(?:chevrolet|chevy|chev|gmc)",t,re.I):
   a=max(0,m.start()-100); b=min(len(t),m.end()+300)
   if spans and a<=spans[-1][1]: spans[-1][1]=max(spans[-1][1],b)
   else: spans.append([a,b])
 print("text len",len(t),"segments",len(spans))
 out="\n...\n".join(t[a:b] for a,b in spans)
 print(out[:5000] if out else t[:1800])
