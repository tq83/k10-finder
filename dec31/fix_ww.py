from common import *
from bs4 import BeautifulSoup
w=open(D+"/cands/ww_11718.html").read()
soup=BeautifulSoup(w,"html.parser")
og=[m.get("content") for m in soup.find_all("meta") if m.get("property") in ("og:image","og:image:secure_url") or m.get("name")=="twitter:image"]
print("og",og)
allu=re.findall(r'''(?:https?:)?(?://|\\/\\/)[^"'<>\s]+''',w)
c=Counter()
ims=[]
for im in soup.find_all("img"):
 for k in ("src","data-src","data-lazy","srcset","data-srcset"):
  if im.get(k):ims.append(im.get(k))
print(len(ims))
for x in ims[:12]:print(x[:250])
hits=list(dict.fromkeys(re.findall(r'https?:[^\s"<>\']{0,200}',w.replace("\\/","/"))))
print([h for h in hits if "dealeraccelerate" in h or "1972-gmc" in h][:20])
