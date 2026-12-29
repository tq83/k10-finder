from common import *
from bs4 import BeautifulSoup
import sys
for k in sys.argv[1:]:
 p=D+"/cands/"+k+".html"
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 print("\n=====",k,soup.title.get_text(" ",strip=True) if soup.title else "")
 for el in soup(["script","style","noscript","svg","nav","header","footer"]):el.decompose()
 h=soup.find("h1")
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 idx=t.find("Stock #")
 if idx<0:idx=t.find(h.get_text(" ",strip=True)) if h else 0
 idx=max(0,idx-150)
 print(t[idx:idx+1500])
 print("availability",set(re.findall(r'schema.org[\\/]*(InStock|SoldOut|OutOfStock|PreOrder|Discontinued)',s)))
