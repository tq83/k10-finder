from common import *
import sys
from bs4 import BeautifulSoup
res=load("upkeep_raw.json")
ok=[r for r in res if r["status"]!=403]
start=int(sys.argv[1]) if len(sys.argv)>1 else 70
for r in ok[start:]:
 t=text(open(D+"/pages/"+r["id"]+".html").read())
 dol=list(dict.fromkeys(re.findall(r'\$\s?[\d,]{4,7}',t)))[:4]
 red="" if norm(r["url"])==norm(r["finalUrl"]) else " REDIRECT->"+r["finalUrl"]
 print(r["id"],r["host"].removeprefix("www."),r["status"],"old",r["oldPrice"],"json",r["prices"][:2],r["avail"][:1],dol,red,"|",r["title"][:70])
