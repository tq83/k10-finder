from parse_dealers import *
import glob
P="/workspace/k10-dashboard/dec30"
def all_sm(base,pat):
 z={}
 for p in glob.glob(base+"/src/"+pat):
  s=open(p,errors="ignore").read()
  for m in re.finditer(r"<url>(.*?)</url>",s,re.S):
   loc=re.search(r"<loc>(.*?)</loc>",m.group(1))
   lm=re.search(r"<lastmod>(.*?)</lastmod>",m.group(1))
   if loc:z[norm(loc.group(1))]=(loc.group(1),lm.group(1) if lm else "")
 return z
cur=all_sm(D,"fourbie_sm*.xml");old=all_sm(P,"fourbie_sm*.xml")
print("fourbie",len(cur),len(old))
for k,(u,lm) in cur.items():
 if k not in old:
  print("added",lm,u,"known" if known(u) else "")
print("removed",len(set(old)-set(cur)))

print("=== GR")
allgr={}
for p in [D+"/src/grauto_inv.html"]+[D+f"/src/gr_p{i}.html" for i in range(2,6)]:
 soup=BeautifulSoup(open(p).read(),"html.parser")
 for a in soup.find_all("a",href=True):
  if a["href"].startswith(("tel:","mailto:")):continue
  u=urljoin("https://www.grautogallery.com",a["href"])
  if re.search(r"grautogallery.com/vehicles/[^/?]+/[^/?]+",u):allgr.setdefault(u,a)
print("GR vehicles",len(allgr))
for u,a in allgr.items():
 if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u) and re.search(r"chev|gmc",u) and not re.search(r"corvette|camaro|chevelle|c10|c-10|c1500|c-1500|c2500|p30|nova|impala|blazer|suburban",u):
  print(" ", "KNOWN" if known(u) else "unseen",u,"|",card(a)[:140])
