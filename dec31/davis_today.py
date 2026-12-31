from parse_dealers import *
from bs4 import BeautifulSoup

def davis(p):
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 out={}
 for h in soup.find_all(["h1","h2","h3","h4","h5"]):
  title=h.get_text(" ",strip=True)
  if not re.search(r"\b(?:19|20)\d\d\b",title):continue
  el=h
  for _ in range(7):
   if el.parent is None:break
   el=el.parent
   t=re.sub(r"\s+"," ",el.get_text(" ",strip=True))
   if re.search(r"Stock\s*#",t,re.I):
    m=re.search(r"Stock\s*#\s*:?\s*([A-Z0-9-]+)",t,re.I)
    if m:
     hrefs=[a["href"] for a in el.find_all("a",href=True) if re.search(r"windowsticker|vehicle|inventory/|details",a["href"],re.I)]
     out[m.group(1)]=dict(title=title,text=t[:260],links=list(dict.fromkeys(hrefs))[:2])
    break
 return out

a={}
for fn in ["davis_sq.html","davis_inv.html"]:
 cur=davis(D+"/src/"+fn)
 old=davis("/workspace/k10-dashboard/dec30/src/"+fn)
 print("===",fn,len(cur),"previous",len(old))
 for k,v in cur.items():
   a[k]=v
   if k not in old or old[k]["text"]!=v["text"] or re.search("coming soon",v["text"],re.I):
     print("NEW" if k not in old else ("SAME" if old[k]["text"]==v["text"] else "CHANGED"),k,v["text"],v["links"])
     if k in old and old[k]["text"]!=v["text"]:print("  BEFORE",old[k]["text"])
 print("removed",[ (k,v["title"]) for k,v in old.items() if k not in cur])

t=text(open(D+"/src/davis4x4.html").read())
i=t.find("Squarebody Trucks",t.find("Squarebody Trucks")+20)
print("=== davis4x4 text len",len(t))
save("davis_current.json",a)
open(D+"/davis4x4.txt","w").write(t)
j=t.find("1987 Chevrolet V-10")
print(t[max(0,j-300):max(0,j-300)+7000])
