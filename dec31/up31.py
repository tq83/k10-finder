from common import *
from bs4 import BeautifulSoup
raw={r["id"]:r for r in load("upkeep_raw.json")}
web={r["id"]:r for r in load("upkeep_web.json")}
cc=load("cc_candidates.json")
for l in db["listings"]:
 i=l["id"]
 if i not in raw:continue
 r=raw[i];w=web.get(i)
 if w and w["status"] in (200,404,410):r={**r,**w}
 host=(urlparse(l["url"]).hostname or "").removeprefix("www.")
 if host=="classiccars.com":
  m=re.search(r"view/(\d+)",l["url"])
  c=cc.get(m.group(1)) if m else None
  if c:
   ps=re.findall(r"\$\s?([\d,]+)",c["text"])
   p=int(ps[-1].replace(",","")) if ps else None
   if p!=l.get("price"):print(i,"CC search",l.get("price"),"->",p,"|",c["text"][-150:])
 if r["status"]!=200:continue
 s=open(D+"/pages/"+i+".html").read()
 t=text(s)
 soup=BeautifulSoup(s,"html.parser")
 h=soup.find("h1");ht=h.get_text(" ",strip=True) if h else ""
 idx=max(0,t.find(ht)) if ht else 0
 op=l.get("price")
 if host=="classiccars.com":
  m=re.search(r"Listing ID:\s*CC-\d+.{0,200}",t)
  print(i,"CC detail",op,"|",ht[:70],"|",m.group(0) if m else t[idx:idx+300])
  continue
 if host in ("hagerty.com","sparkysmachines.com") or (host=="davis4x4.com"):
  print(i,host,op,"|",ht,"|",t[idx:idx+650])
 if host=="craigslist.org":
  ps=[x.get_text(" ",strip=True) for x in soup.select(".price")]
  v=re.sub(r"[^0-9]","",ps[0]) if ps else ""
  if not ps or (v and int(v)!=op) or not soup.select_one("#postingbody"):
    print(i,"CL",op,ps,ht)
 prev="/workspace/k10-dashboard/dec30/pages/"+i+".html"
 pt=text(open(prev).read()) if os.path.exists(prev) else ""
 # dollar differences
 a=set(re.findall(r"\$\s?\d[\d,]{3,}",pt));b=set(re.findall(r"\$\s?\d[\d,]{3,}",t))
 if pt and op is not None:
  old=f"$"+format(int(op),",")
  if old.replace(",", "") in pt.replace(",", "") and old.replace(",","") not in t.replace(",",""):
    print(i,host,"old price disappeared",op,"new dollars",sorted(b-a)[:8])
 elif not pt:
  print(i,host,"no previous page",op,ht,"|",t[idx:idx+350])
 for m in list(dict.fromkeys(z.group(0) for z in re.finditer(r".{0,55}(?:\bSOLD\b|\bSold for\b|this vehicle has been sold|This Vehicle Has Sold|no longer available|has been deleted|posting has expired|[Ss]ale [Pp]ending|[Pp]ending [Ss]ale|Vehicle Not Found|under contract).{0,55}",t)))[:8]:
   key=re.sub(r"\d","",m)
   if key not in re.sub(r"\d","",pt):
    print(i,host,"NEW FLAG",m)
