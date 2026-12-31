from parse_dealers import *
from bs4 import BeautifulSoup
import glob

P="/workspace/k10-dashboard/dec30/src/"
print("=== Hagerty")
hs={}
for p in sorted(glob.glob(D+"/src/hag_*.html")):
 soup=BeautifulSoup(open(p).read(),"html.parser")
 for a in soup.find_all("a",href=True):
  if "/marketplace/auction/" in a["href"] or "/marketplace/classified/" in a["href"]:
   u=urljoin("https://www.hagerty.com",a["href"])
   t=re.sub(r"\s+"," ",a.get_text(" ",strip=True))
   if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u+t) and re.search(r"chev|gmc",u+t,re.I):
    hs[norm(u)]=(u,t)
for k,(u,t) in hs.items():
 print("SEEN" if k in seen else "NEW ",u.replace("https://www.hagerty.com",""),"|",t[:180])

print("=== compare all links in paired pages")
out={}
for fn in sorted(os.listdir(D+"/src")):
 if fn.startswith("cc2_") or fn.startswith("gr_p"):continue
 p=D+"/src/"+fn;q=P+fn
 if not os.path.exists(q):continue
 try:
  s=open(p).read();o=open(q).read()
 except:continue
 def get(x):
  z=set(html.unescape(v) for v in re.findall(r'href=["\']([^"\']+)["\']',x))
  z.update(re.findall(r"<loc>([^<]+)</loc>",x))
  return z
 for u in get(s)-get(o):
  if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u) and re.search(r"chev|gmc|k-?10|k-?15|v-?10",u,re.I):
   if re.search(r"corvette|camaro|chevelle|impala|suburban|blazer|el-camino|jimmy|bel-air|malibu|nova",u,re.I):continue
   out.setdefault(u,fn)
for u,fn in out.items():print(fn,u)

print("=== BaT embedded data keys")
s=open(D+"/src/bat_auctions.html").read()
for m in re.finditer(r"var\s+(auctions\w+)\s*=\s*",s):
 try:
  o,_=json.JSONDecoder().raw_decode(s[m.end():])
  print(m.group(1),{k:v for k,v in o.items() if not isinstance(v,(list,dict))}, "items",len(o.get("items",[])) if isinstance(o,dict) else "")
 except Exception as e: print(m.group(1),str(e)[:80])
