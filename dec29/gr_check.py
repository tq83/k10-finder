from parse_dealers import *
import glob

# map nickname to URLs from yesterday's GR pages, only as URL lookup
mapping={}
for p in glob.glob("/workspace/k10-runs/dec28/pages/*grauto*.html")+glob.glob("/workspace/k10-runs/dec28/pages/gr_*.html")+glob.glob("/workspace/k10-dashboard/dec27/d_grauto.html"):
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 for a in soup.find_all("a",href=True):
  if not re.search(r"/vehicles/[^/]+/[^/]+",a["href"]):continue
  u=urljoin("https://www.grautogallery.com/",a["href"])
  el=a
  for _ in range(6):
   if el.parent is None:break
   par=el.parent
   links={x["href"] for x in par.find_all("a",href=True) if re.search(r"/vehicles/[^/]+/[^/]+",x["href"])}
   if len(links)>1:break
   el=par
  mapping[u]=re.sub(r"\s+"," ",el.get_text(" ",strip=True))

for n in range(2,6):
 s=open(f"{D}/wf_gr_p{n}.md").read()
 print("== page",n,"vehicle count",len(re.findall(r"Offered at:",s)))
 chunks=s.split("Offered at:")[1:]
 for c in chunks:
  t=re.sub(r"\s+"," ",c)
  m=re.search(r"###\s*(19(?:6[7-9]|7\d|8[0-7])\s+(?:Chevrolet|GMC|Chevy).*?)(?:#{2,4}|$)",t)
  if not m:continue
  title=m.group(1).strip()
  if re.search(r"suburban|corvette|jimmy|el camino|camaro|impala|chevelle|p30|nova",title,re.I):continue
  nick=re.search(r'####\s*[“"]([^”"]+)',t)
  nk=nick.group(1) if nick else ""
  urls=[u for u,v in mapping.items() if nk and nk.lower() in v.lower()]
  states=[("SEEN " if known(u) else "NEW ")+u for u in urls]
  print(t[:230],"=>",states)

for n in range(2,5):
 s=open(f"{D}/wf_fl_p{n}.md").read()
 lines=[l.strip() for l in s.splitlines() if l.strip()]
 print("== fastlane",n,lines[-6:])
 for i,l in enumerate(lines):
  if re.match(r"19(?:6[7-9]|7\d|8[0-7])\s+(Chevrolet|GMC|Chevy)",l):
    print(" | ".join(lines[i:i+5]))
