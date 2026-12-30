from common import *
from bs4 import BeautifulSoup
import sys

res={r["id"]:r for r in load("upkeep_raw.json")}
mode=sys.argv[1] if len(sys.argv)>1 else "all"
for l in db["listings"]:
 r=res.get(l["id"])
 if not r:continue
 p=D+"/pages/"+l["id"]+".html"
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 h=soup.find("h1")
 ht=h.get_text(" ",strip=True) if h else ""
 for el in soup(["script","style","noscript","svg","nav","header","footer"]):el.decompose()
 t=re.sub(r"\s+"," ",soup.get_text(" ",strip=True))
 idx=t.find(ht) if ht else 0
 idx=max(0,idx)
 seg=t[idx:idx+1600]
 host=urlparse(l["url"]).hostname.removeprefix("www.")
 # structured offers
 offers=[]
 for sc in BeautifulSoup(s,"html.parser").find_all("script",type="application/ld+json"):
  try:j=json.loads(sc.string or sc.get_text())
  except:continue
  def walk(o):
   if isinstance(o,dict):
    if "offers" in o:
      of=o["offers"]
      if isinstance(of,dict):offers.append((of.get("price"),str(of.get("availability","")).split("/")[-1]))
      else:offers.append(str(of)[:100])
    for v in o.values():
     if isinstance(v,(dict,list)):walk(v)
   elif isinstance(o,list):
    for v in o:walk(v)
  walk(j)
 flags=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,50}(?:\bsold\b|no longer available|has been deleted|posting has expired|auction has ended|listing has ended|pending|vehicle not found|coming soon).{0,70}",seg,re.I)))[:3]
 red="" if norm(l["url"])==norm(r["finalUrl"]) else " REDIRECT "+r["finalUrl"]
 dollars=list(dict.fromkeys(re.findall(r"\$\s?\d[\d,]{3,}",seg)))[:4]
 op=l.get("price")
 match=False
 if op is not None:
   vals=[re.sub(r"[^0-9.]","",d) for d in dollars]
   match=any(v and float(v)==float(op) for v in vals if re.fullmatch(r"\d+(?:\.\d+)?",v))
   for of in offers:
    if isinstance(of,tuple):
     try:match=match or float(of[0])==float(op)
     except:pass
 suspicious=r["status"]!=200 or red or flags or not match or any(isinstance(of,tuple) and of[1] not in ("InStock","") for of in offers)
 if mode=="suspect" and not suspicious:continue
 if mode not in ("all","suspect") and l["id"] not in sys.argv[1:]:continue
 print(l["id"],host,r["status"],"old",op,"offers",offers[:2],"dollars",dollars,red,"|",ht[:75],"|",flags)
