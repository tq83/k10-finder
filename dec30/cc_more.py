from common import *
from bs4 import BeautifulSoup
for fn in ["cc2_k10.html","cc2_gmc.html","cc2_early.html"]:
 s=open(D+"/src/"+fn).read()
 t=text(s)
 print("==",fn)
 for m in list(re.finditer(r"(?i)(\d[\d,]*\s+(?:results|listings|vehicles|matches)|showing.{0,80}|page \d+.{0,40}|next page)",t))[:12]:
   print(m.group(0))
 print("CC ids",len(set(re.findall(r"CC-(\d+)",s))),"view",len(set(re.findall(r"view/(\d+)",s))))
 soup=BeautifulSoup(s,"html.parser")
 for a in soup.find_all("a",href=True):
  h=a["href"]
  if re.search(r"[?&](p|page)=\d|next",h,re.I): print(h)
