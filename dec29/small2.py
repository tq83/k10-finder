from common import *
from bs4 import BeautifulSoup
import sys

for fn in sys.argv[1:]:
 p=fn if fn.startswith("/") else D+"/src/"+fn
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 print("\n==========",fn,"|",soup.title.get_text(" ",strip=True) if soup.title else "")
 links={}
 for a in soup.find_all("a",href=True):
   u=a["href"]
   lab=re.sub(r"\s+"," ",a.get_text(" ",strip=True))
   if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u+" "+lab) and re.search(r"chev|gmc|k-?10|k-?15|silverado|sierra|4x4|4wd",u+" "+lab,re.I):
      links.setdefault(u,lab)
 print("links",len(links))
 for u,lab in list(links.items())[:60]:
   print("SEEN" if norm(urljoin("https://example.com",u)) in seen else "    ",u[:160],"|",lab[:130])
