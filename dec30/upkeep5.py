from common import *
from bs4 import BeautifulSoup

for l in db["listings"]:
 i=l["id"];host=(urlparse(l["url"]).hostname or "").removeprefix("www.")
 p=D+"/pages/"+i+".html"
 if not os.path.exists(p) or host=="barrett-jackson.com":continue
 s=open(p).read()
 t=text(s)
 if host=="classiccardeals.com":
  soup=BeautifulSoup(s,"html.parser");h=soup.find("h1")
  ht=h.get_text(" ",strip=True) if h else ""
  m=re.search(re.escape(ht)+r"\s+(.{0,55}?Engine:)",t) if ht else None
  v=m.group(1) if m else "NOT FOUND"
  if not m or f'{l["price"]:,}' not in v:
   print(i,"CCD",l["price"],v)
  continue
 if host=="classiccars.com":
  if len(s)<1000:continue
  ms=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,80}(?:\bSOLD\b|\bSold\b|no longer available|[Ss]ale [Pp]ending|[Pp]ending [Ss]ale|[Ll]isting (?:has )?(?:expired|removed)|[Tt]his (?:vehicle|listing) (?:is|has)).{0,80}",t)))
  if ms:print(i,"CC flags",ms[:4])
  continue
 offers=[]
 for sc in BeautifulSoup(s,"html.parser").find_all("script",type="application/ld+json"):
  try:j=json.loads(sc.string or sc.get_text())
  except:continue
  def walk(o):
   if isinstance(o,dict):
    if "price" in o and ("availability" in o or o.get("@type") in ("Offer","AggregateOffer")):offers.append((o.get("price"),str(o.get("availability","")).split("/")[-1]))
    for v in o.values():
     if isinstance(v,(dict,list)):walk(v)
   elif isinstance(o,list):
    for v in o:walk(v)
  walk(j)
 if offers or host in ("hagerty.com","carsforsale.com","dmgautoabq.com"):
   print(i,host,l.get("price"),offers[:3], ("title:"+ (BeautifulSoup(s,"html.parser").title.get_text(" ",strip=True)[:90] if BeautifulSoup(s,"html.parser").title else "")))
