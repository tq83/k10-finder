from common import *
from bs4 import BeautifulSoup

s=open(D+"/cands/fb_87gmc.html").read().replace("\\/","/")
soup=BeautifulSoup(s,"html.parser")
urls=re.findall(r'''https?://[^\s"'<>()\\]+\.(?:jpe?g|png|webp)(?:\?[^\s"'<>()\\]*)?''',html.unescape(s),re.I)
c=Counter()
for u in urls:
 p=urlparse(u);c[p.hostname+"/"+"/".join(p.path.split("/")[1:3])]+=1
print("fourbie",c.most_common(20))
for sc in soup.find_all("script",type="application/ld+json"):
 try:
  j=json.loads(sc.string or "")
  print("LD",json.dumps(j)[:1800])
 except:pass

s=open(D+"/cands/davis_87v10.html").read().replace("\\/","/")
ds=list(dict.fromkeys(re.findall(r'''https?://[^\s"'<>()\\]*(?:1GCEV14K7HJ142893)[^\s"'<>()\\]*''',s)))
print("davis",len(ds),ds[:30])

a=[x for x in load("bj_relevant.json") if str(x["item_id"])=="307090"][0]
print("bj",a["main_image_url"],json.dumps(a["images"][:3])[:1200])
bj=next(l for l in db["listings"] if "barrett-jackson" in l["url"] and l.get("auctionEnd"))
print("bj example",json.dumps({k:v for k,v in bj.items() if k!="imageUrls"})[:2200])
print("keys",sorted(set(k for l in db["listings"] for k in l)))
