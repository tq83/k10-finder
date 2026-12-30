from common import *
from bs4 import BeautifulSoup
a=load("davis_current.json")
allrows={}
for p in [D+"/src/davis4x4.html"]+[D+f"/src/x_davis_p{i}.html" for i in [2,3,4]]:
 s=open(p).read();t=text(s)
 end=t.find("x Send Request First Name")
 st=t.find("Page 4 ")
 body=t[st+7:end if end>0 else len(t)]
 # split at View Video + Compare? use titles preceding Recently / colors
 starts=[m.start() for m in re.finditer(r"\b(?:19|20)\d\d\s+[A-Za-z]",body)]
 # Use links to vehicle pages
 soup=BeautifulSoup(s,"html.parser")
 for el in soup.find_all(string=re.compile(r"View Photos")):
   par=el.parent
   card=par
   for _ in range(8):
    if card is None:break
    ct=re.sub(r"\s+"," ",card.get_text(" ",strip=True))
    if ct.count("View Photos")>1:
      card=None;break
    if ("Text Us" in ct) and re.search(r"miles|Exempt",ct,re.I):
      break
    card=card.parent
   if card is None:continue
   ct=re.sub(r"\s+"," ",card.get_text(" ",strip=True))
   links=[x["href"] for x in card.find_all("a",href=True)]
   allrows[ct]=links

for ct,links in allrows.items():
 match=[k for k in a if re.search(r"(?<![A-Z0-9])"+re.escape(k)+r"(?![A-Z0-9])",ct)]
 if not match:
   # shorter stock codes
   match=[k for k in a if k in ct]
 if match:
  k=max(match,key=len)
  p1=re.search(r"\$\s?([\d,]+)",ct)
  p2=re.search(r"\$\s?([\d,]+)",a[k]["text"])
  v1=p1.group(1) if p1 else None
  v2=p2.group(1) if p2 else None
  print("DIFF" if v1!=v2 else "same",k,"davis4x4",v1,"davisautosales",v2,"|",a[k]["title"])
 else:
  print("UNMATCHED",ct[:300],list(dict.fromkeys(links))[:2])
print("rows",len(allrows))
