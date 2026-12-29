from common import *
from bs4 import BeautifulSoup

allknown=list(seen_lines)
for sec in ("listings","removed","comps"):
 for x in db[sec]:
  if x.get("url"): allknown.append(x["url"])

def hostkey(u):
 h=(urlparse(u).hostname or "").lower().removeprefix("www.")
 if h=="uniquemankato.com": h="uniqueclassiccars.com"
 return h

def stock(u):
 m=re.search(r"/vehicles/([^/?#]+)/",u)
 return (hostkey(u),m.group(1).lower()) if m else None
stocks=set(s for s in (stock(m.group(0)) for l in allknown for m in re.finditer(r"https?://\S+",l)) if s)

def known(u):
 return norm(u) in seen or (stock(u) is not None and stock(u) in stocks)

def card(a):
 el=a
 best=a
 for _ in range(7):
  p=el.parent
  if p is None: break
  links=set(x.get("href") for x in p.find_all("a",href=True))
  t=re.sub(r"\s+"," ",p.get_text(" ",strip=True))
  if len(t)>900: break
  el=p
  if re.search(r"\$\s?[\d,]{4,}|sold|call for|coming soon",t,re.I):
   best=p
   if len(t)>60: break
  best=p
 return re.sub(r"\s+"," ",best.get_text(" ",strip=True))

if __name__=="__main__":
 src=load("sources.json")
 found={}
 for fn,v in src.items():
  if v["status"]!=200: continue
  h=hostkey(v["final"])
  if h in ("bringatrailer.com","barrett-jackson.com"):continue
  s=open(D+"/src/"+fn).read()
  if fn.endswith(".xml"):
   for u in re.findall(r"<loc>([^<]+)</loc>",s):
    found.setdefault(norm(u),dict(url=u,file=fn,card=""))
   continue
  soup=BeautifulSoup(s,"html.parser")
  for a in soup.find_all("a",href=True):
   u=urljoin(v["final"],a["href"])
   if not u.startswith("http"):continue
   label=re.sub(r"\s+"," ",a.get_text(" ",strip=True))
   if re.search(r"/vehicles/[^/]+/[^/]+|/listings?/|/inventory/.+|/vehicle-details/|/used[-/]|/cars/|/marketplace/(auction|classified)/|/listing/",u,re.I) or re.search(r"19(6[7-9]|7\d|8[0-7]).{0,20}(chevrolet|chevy|gmc)",label,re.I):
    k=norm(u)
    if k not in found or not found[k]["card"]:
      found[k]=dict(url=u,file=fn,card=card(a))
 sm=load("sitemap_unseen.json")
 for name,v in sm.items():
  for u in v["unseen"]:
   found.setdefault(norm(u),dict(url=u,file="sitemap:"+name,card=""))

 cands=[]
 for k,x in found.items():
  u=x["url"]
  blob=(u+" "+x["card"]).lower()
  # Determine primarily from URL; cards can help if URL has no year
  path=urlparse(u).path.lower()
  check=path if re.search(r"19\d\d",path) else blob
  if not re.search(r"19(6[7-9]|7\d|8[0-7])",check):continue
  if not re.search(r"chevrolet|chevy|gmc",check):continue
  if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el-camino|el camino|nova\b|impala|monte|malibu|s-10|s10|s15|corvair|panel|carryall|caprice|bel-air|belair|g20|g30|vandura",path):continue
  x["known"]=known(u)
  cands.append(x)
 save("dealer_candidates.json",cands)
 print(Counter((x["file"].split(":")[0] if x["file"].startswith("sitemap") else hostkey(x["url"]),x["known"]) for x in cands))
