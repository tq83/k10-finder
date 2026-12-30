from common import *
from bs4 import BeautifulSoup

raw={r["id"]:r for r in load("upkeep_raw.json")}
web={r["id"]:r for r in load("upkeep_web.json")}
for l in db["listings"]:
 i=l["id"]
 r=raw.get(i)
 if not r:continue
 w=web.get(i)
 if w and (w["status"] in (200,404,410) or r["status"]!=200):r={**r,**w}
 if r["status"]!=200:
   if "barrett-jackson" not in l["url"]:print(i,"STATUS",r["status"],l["url"])
   continue
 s=open(D+"/pages/"+i+".html").read()
 soup=BeautifulSoup(s,"html.parser")
 title=soup.title.get_text(" ",strip=True) if soup.title else ""
 h=soup.find("h1");ht=h.get_text(" ",strip=True) if h else ""
 t=text(s)
 prevp="/workspace/k10-dashboard/dec29/pages/"+i+".html"
 pt=text(open(prevp).read()) if os.path.exists(prevp) else ""
 pat=r".{0,65}(?:\bSOLD\b|\bSold\b|This vehicle has sold|this vehicle has been sold|no longer available|has been deleted|posting has expired|expired|auction has ended|listing has ended|[Ss]ale [Pp]ending|[Pp]ending [Ss]ale|\bPENDING\b|Vehicle Not Found|vehicle not found|COMING SOON|Coming Soon|under contract).{0,75}"
 flags=list(dict.fromkeys(m.group(0) for m in re.finditer(pat,t)))
 newflags=[f for f in flags if f not in pt]

 price=None
 m=re.search(r"Listing ID:\s*CC-\d+\s+Price:\s*(.{0,50}?)(?:Location:|$)",t)
 if m:
   price=m.group(1).strip()
 else:
   idx=t.find(ht,t.find(ht)+len(ht)) if ht else -1
   # find heading near beginning
   idx=t.find(ht) if ht else 0
 issues=[]
 red=""
 if norm(l["url"])!=norm(r["finalUrl"]):
   red=r["finalUrl"]
 op=l.get("price")
 offer=list(dict.fromkeys(re.findall(r'"price"\s*:\s*"?([\d.]+)',s)))
 av=list(dict.fromkeys(re.findall(r'"availability"\s*:\s*"([^"]+)',s)))
 no_title=not ht
 out=False
 priceinfo=""
 if price is not None:
   pm=re.search(r"\$\s?([\d,]+)",price)
   if pm:
     v=int(pm.group(1).replace(",",""))
     if v!=op:out=True
   elif "Auction" not in price or op:out=True
   priceinfo=price
 else:
   nums=[]
   idx=max(0,t.find(ht)) if ht else 0
   seg=t[idx:idx+1200]
   ds=list(dict.fromkeys(re.findall(r"\$\s?(\d{1,3}(?:,\d{3})+)",seg)))
   nums=[int(d.replace(",","")) for d in ds]
   if op is not None:
     present=any(n==op for n in nums) or any(abs(float(o)-float(op))<.01 for o in offer if o.replace(".","",1).isdigit())
     if not present:out=True
   priceinfo=f"json={offer[:3]} near={ds[:3]}"
 badav=[a for a in av if not a.endswith("InStock")]
 if out or newflags or badav or no_title or (red and "bnbautosales.com" not in red):
   print(i,urlparse(l["url"]).hostname.removeprefix("www."),"old",op,"|",priceinfo,"|",badav,"|",ht[:90],"| flags",newflags[:3],"|",red)
