from parse_dealers import *
from bs4 import BeautifulSoup
import glob

P="/workspace/k10-dashboard/dec29"
src=load("sources.json")
grfiles=sorted(glob.glob(P+"/wf_gr*.md"))

def links(path,base):
 s=open(path,errors="ignore").read()
 out={}
 for a in BeautifulSoup(s,"html.parser").find_all("a",href=True):
  try: u=urljoin(base,a["href"]).split("#")[0]
  except ValueError: continue
  if not u.startswith("http"):continue
  lab=re.sub(r"\s+"," ",a.get_text(" ",strip=True))
  if u not in out or (lab and len(lab)>len(out[u][0])):out[u]=(lab,a)
 return out

if __name__=="__main__":
 files=dict((k,v["url"]) for k,v in src.items())
 files.update({"sparkys_cars.html":"https://sparkysmachines.com/our-cars/","canyon_p3.html":"https://www.canyonstateclassics.com/vehicles?page=3"})
 for p in range(2,7):files[f"gr_p{p}.html"]=f"https://www.grautogallery.com/vehicles?page={p}"
 for fn,base in files.items():
  if fn.startswith(("s_","bj_","bat_","cc_")) or fn.endswith((".xml",".json")):continue
  path=D+"/src/"+fn
  if not os.path.exists(path):continue
  cur=links(path,base)
  pp=P+"/src/"+fn
  old=links(pp,base) if os.path.exists(pp) else {}
  oldn={norm(u) for u in old}
  printed=False
  for u,(lab,a) in cur.items():
   if not re.search(r"/vehicles/|/vehicle/|/inventory/.|/listing/|/cars?/|/auto-sales/|/marketplace/(auction|classified)/|windowsticker|/used|/product",u):continue
   blob=u+" "+lab
   c=card(a)
   relevant=re.search(r"chev|gmc|k-?10|k-?15|v-?10",blob,re.I) and re.search(r"19(?:6[7-9]|7\d|8[0-7])",blob)
   ambiguous=not re.search(r"(?:19|20)\d\d",blob) and re.search(r"windowsticker|/cars/|/product/|coming",u+" "+lab,re.I)
   if not(relevant or ambiguous):continue
   isnew=norm(u) not in oldn
   if isnew or (fn.startswith("gr_p") and relevant and not known(u)):
     print(fn,"NEWLINK" if isnew else "old","KNOWN" if known(u) else "unseen",u,"|",c[:220])
