from common import *
from bs4 import BeautifulSoup
import difflib

raw={r["id"]:r for r in load("upkeep_raw.json")}
web={r["id"]:r for r in load("upkeep_web.json")}
for l in db["listings"]:
 i=l["id"]
 if i not in raw:continue
 r=raw[i];w=web.get(i)
 st=w["status"] if w and w["status"]==200 else r["status"]
 if st!=200:continue
 s=open(D+"/pages/"+i+".html").read()
 t=text(s)
 pp="/workspace/k10-dashboard/dec29/pages/"+i+".html"
 if not os.path.exists(pp):
  print(i,"no previous");continue
 pt=text(open(pp).read())
 host=urlparse(l["url"]).hostname.removeprefix("www.")
 # compare beginning of content after title
 def core(x):
   # crop around common main content
   return x
 a=pt.split();b=t.split()
 if a==b:continue
 # Use chunks to reduce noise; inspect only first 6000 words
 sm=difflib.SequenceMatcher(None,a[:2500],b[:2500],autojunk=True)
 changes=[]
 for tag,i1,i2,j1,j2 in sm.get_opcodes():
  if tag=="equal":continue
  old=" ".join(a[max(0,i1-5):min(len(a),i2+5)])
  new=" ".join(b[max(0,j1-5):min(len(b),j2+5)])
  delta=" ".join(a[i1:i2])+" | "+" ".join(b[j1:j2])
  if not re.search(r"\$|sold|Sold|SOLD|pending|Pending|not found|Not Found|deleted|expired|available|Price|price|Contact Seller",delta):continue
  changes.append((old[:250],new[:250]))
 if changes:
   print("\n==",i,host,"price",l.get("price"),"changes",len(changes))
   for old,new in changes[:3]:
     print(" -",old)
     print(" +",new)

print("\n=== CCD pending around main")
for l in db["listings"]:
 if "classiccardeals.com" not in l["url"]:continue
 i=l["id"];s=open(D+"/pages/"+i+".html").read()
 soup=BeautifulSoup(s,"html.parser");h=soup.find("h1")
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 if h:
   el=h
   for _ in range(4):
    if el.parent:el=el.parent
    ct=re.sub(r"\s+"," ",el.get_text(" ",strip=True))
    if len(ct)>250:break
   print(i,l.get("price"),ct[:330])
