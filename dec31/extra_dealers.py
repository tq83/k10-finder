from common import *
from bs4 import BeautifulSoup

def links(fn,base):
 s=open(D+"/src/"+fn).read()
 out={}
 for a in BeautifulSoup(s,"html.parser").find_all("a",href=True):
  u=urljoin(base,a["href"])
  out.setdefault(u,re.sub(r"\s+"," ",a.get_text(" ",strip=True)))
 return out

for fn,base in [("sparkys.html","https://sparkysmachines.com/"),("canyon_p2.html","https://www.canyonstateclassics.com/vehicles"),("downsouth.html","https://downsouthindustriesllc.com/showroom/")]:
 print("==",fn)
 for u,l in links(fn,base).items():
  if re.search(r"page=|cars|inventory|showroom|vehicle|chevrolet|gmc|truck",u,re.I) and urlparse(u).hostname and urlparse(base).hostname.removeprefix("www.") in urlparse(u).hostname:
    print(u,"|",l[:100])
