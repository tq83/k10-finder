from common import *
from bs4 import BeautifulSoup
by={l["id"]:l for l in db["listings"]}
for i in ["k10-137","k10-299","k10-334","k10-351","k10-177","k10-367"]:
 l=by[i]; s=open(D+"/pages/"+i+".html").read()
 soup=BeautifulSoup(s,"html.parser")
 print("\n=====",i,l["year"],l["make"],l["model"],l["price"],l["url"])
 for el in soup(["script","style","noscript","svg","nav","header","footer"]):el.decompose()
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 h=soup.find("h1")
 idx=t.find(h.get_text(" ",strip=True)) if h else 0
 print(t[max(0,idx):max(0,idx)+1100])

print("\n===== fourbie new")
s=open(D+"/cands/fb_87gmc.html").read()
print(text(s)[:2200])
a=[x for x in load("bj_relevant.json") if str(x["item_id"])=="307090"][0]
print("\n===== BJ")
print(json.dumps({k:v for k,v in a.items() if k!="images"},ensure_ascii=False))
print("images",len(a["images"]),json.dumps(a["images"][:2])[:600])
