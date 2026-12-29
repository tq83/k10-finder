from dupes import *
for term in ["87C2893","17,605","17605","1275298"]:
 print("===",term)
 for line in seen_lines:
  if term.lower() in line.lower():print("seenfile",line)
 for sec in ("listings","removed","comps"):
  for l in db[sec]:
   if term.lower() in json.dumps(l,ensure_ascii=False).lower():print(brief(sec,l))

u="https://www.davisautosales.com/windowsticker/vehicle/1275298/1987_CHEVROLET_V-10"
from bs4 import BeautifulSoup
for fn in ["davis_sq.html","davis_inv.html"]:
 s=open(D+"/src/"+fn).read()
 soup=BeautifulSoup(s,"html.parser")
 for a in soup.find_all("a",href=True):
  if "1275298" in a["href"] or "87C2893" in a["href"]:
   print("link",fn,a["href"])
# nearby links around the stock
s=open(D+"/src/davis_sq.html").read()
i=s.find("87C2893")
print(re.findall(r'href="([^"]+)"',s[max(0,i-6000):i+3000]))
