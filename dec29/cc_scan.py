from common import *
from bs4 import BeautifulSoup
import glob

blob="\n".join(seen_lines)+"\n"+json.dumps(db)
known=set(re.findall(r"listings/view/(\d+)",blob))
allc={}
for p in sorted(glob.glob(D+"/src/cc2_*.html")):
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 groups={}
 for a in soup.find_all("a",href=True):
  m=re.search(r"/listings/view/(\d+)",a["href"])
  if m: groups.setdefault(m.group(1),[]).append(a)
 print("==",os.path.basename(p),len(groups),"pagination",sorted(set(re.findall(r'[?&]p=(\d+)',s)))[:12])
 for i,aa in groups.items():
  a=aa[0]
  el=a
  for _ in range(8):
   par=el.parent
   if par is None:break
   ids=set(re.findall(r"/listings/view/(\d+)",str(par)))
   if len(ids)>1:break
   el=par
  t=re.sub(r"\s+"," ",el.get_text(" ",strip=True))
  u=urljoin("https://classiccars.com/",a["href"])
  allc.setdefault(i,dict(id=i,url=u,text=t,known=i in known))
save("cc_candidates.json",allc)
for i,x in allc.items():
 if not x["known"]:
  print("NEW",i,x["url"],"|",x["text"][:350])
print("known",sum(x["known"] for x in allc.values()),"total",len(allc))
