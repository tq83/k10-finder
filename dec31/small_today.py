from parse_dealers import *
from bs4 import BeautifulSoup
import difflib, glob

files=["davis_sq.html","davis_inv.html","davis4x4.html","bird.html","pc.html","downsouth.html","sparkys.html","sparkys_cars.html","duc.html","fourbie.html","canyon.html","canyon_veh.html","canyon_p2.html","canyon_p3.html","bnb.html"]
for fn in files:
 p=D+"/src/"+fn
 if not os.path.exists(p):print("missing",fn);continue
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 title=soup.title.get_text(" ",strip=True) if soup.title else ""
 print("\n=====",fn,title,"len",len(s))
 t=text(s)
 pp="/workspace/k10-dashboard/dec30/src/"+fn
 old=open(pp).read() if os.path.exists(pp) else ""
 ot=text(old)
 def chunks(x,fn):
   return [m.group(0) for m in re.finditer(r".{0,20}\b19(?:6[7-9]|7\d|8[0-7])\b.{0,180}",x)]
 # headings
 heads=[]
 for h in soup.find_all(["h1","h2","h3","h4","h5"]):
   z=re.sub(r"\s+"," ",h.get_text(" ",strip=True))
   if z:heads.append(z)
 oldheads=set()
 if old:
  for h in BeautifulSoup(old,"html.parser").find_all(["h1","h2","h3","h4","h5"]):
   oldheads.add(re.sub(r"\s+"," ",h.get_text(" ",strip=True)))
 print("headings",len(heads),"new",[h for h in heads if h not in oldheads][:30])
 rel=[h for h in heads if re.search(r"chev|gmc|k-?10|4x4|square",h,re.I)]
 print("related",rel[:40])
 tokens=lambda x: re.findall(r"\b19(?:6[7-9]|7\d|8[0-7])\s+(?:Chevrolet|Chevy|GMC)\b.{0,100}",x,re.I)
 a=tokens(ot);b=tokens(t)
 print("mentions",len(b),"changed",[x for x in b if x not in a][:12])
 coming=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,60}coming soon.{0,100}",t,re.I)))
 if coming:print("coming",coming[:10])

print("\n===== GR full")
for p in [D+"/src/grauto_inv.html"]+[D+f"/src/gr_p{i}.html" for i in range(2,7)]:
 soup=BeautifulSoup(open(p).read(),"html.parser")
 found={}
 for a in soup.find_all("a",href=True):
  u=urljoin("https://www.grautogallery.com",a["href"]) if not a["href"].startswith("tel:") else ""
  if re.search(r"grautogallery.com/vehicles/[^/?]+/[^/?]+",u):
   found.setdefault(u,a)
 print(os.path.basename(p),"vehicles",len(found))
 for u,a in found.items():
  if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u) and re.search(r"chev|gmc",u) and not re.search(r"corvette|camaro|chevelle|c10|c-10|c1500|c-1500|c2500|p30|nova|impala",u):
   print(" ", "KNOWN" if known(u) else "unseen",u,"|",card(a)[:180])
