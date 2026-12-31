from dealer_today import *
import glob

print("=== dealer card price changes vs yesterday for tracked")
def collect(base):
 out={}
 src=json.load(open(base+"/sources.json"))
 fs={k:v["url"] for k,v in src.items() if v["status"]==200}
 for p in glob.glob(base+"/src/gr_p*.html"):
  fs[os.path.basename(p)]="https://www.grautogallery.com/vehicles"
 for fn,u0 in fs.items():
  if fn.startswith(("bat_","bj_","cc")) or fn.endswith((".xml",".json")):continue
  p=base+"/src/"+fn
  if not os.path.exists(p):continue
  s=open(p,errors="ignore").read()
  if "196" not in s and "197" not in s and "198" not in s:continue
  soup=BeautifulSoup(s,"html.parser")
  for a in soup.find_all("a",href=True):
   try:u=urljoin(u0,a["href"])
   except ValueError:continue
   out.setdefault(norm(u),(a,fn))
 return out

cur=collect(D);old=collect(P)
for l in db["listings"]:
 k=norm(l["url"])
 if k in cur and k in old:
  a=card(cur[k][0]);b=card(old[k][0])
  pa=re.findall(r"\$\s?[\d,]+",a);pb=re.findall(r"\$\s?[\d,]+",b)
  if pa!=pb:print(l["id"],l.get("price"),cur[k][1],"before",pb[:4],"now",pa[:4],"|",a[:160])

print("=== worldwide / main dealer inventory freshness")
for fn in ["worldwide.html","grauto_inv.html","fastlane_inv.html","unique_inv.html","vanguard_inv.html","volo_inv.html","streetside_inv.html","ccd_inv.html","bird.html","duc.html","pc.html","canyon_veh.html","gateway.html"]:
 s=open(D+"/src/"+fn).read()
 soup=BeautifulSoup(s,"html.parser")
 n=0;un=[]
 for a in soup.find_all("a",href=True):
  try:u=urljoin(src.get(fn,{}).get("url",""),a["href"])
  except ValueError:continue
  if re.search(r"19(?:6[7-9]|7\d|8[0-7])",urlparse(u).path) and re.search(r"k-?10|k-?15|k1500|v-?10|v1500|4x4|4wd",urlparse(u).path,re.I):
   n+=1
   if not known(u) and not re.search("blazer|suburban|jimmy",u,re.I):
    un.append((u,card(a)[:160]))
 print(fn,src.get(fn,{}).get("status"),"relevant links",n,"unseen",len(set(u for u,c in un)))
 if fn=="worldwide.html":
  for x in list(dict.fromkeys(un))[:20]:print(" ",x)

print("=== BaT")
s=open(D+"/src/bat_auctions.html").read()
for m in re.finditer(r"var\s+(auctions\w+)\s*=\s*",s):
 try:
  o,_=json.JSONDecoder().raw_decode(s[m.end():])
  if isinstance(o,dict):print(m.group(1),{k:v for k,v in o.items() if k not in ("items","locations")},len(o.get("items",[])))
 except Exception:pass

bt=text(open(D+"/pages/k10-415.html").read())
i=bt.find("Current Bid")
print("bat detail",bt[max(0,i-100):i+300])

print("=== auctions")
for l in db["listings"]:
 if l.get("priceType")=="bid" or l.get("auctionEnd"):
  h=urlparse(l["url"]).hostname
  if "barrett" not in h:print(l["id"],l.get("price"),l.get("auctionEnd"),l["url"])

print("=== 346")
u=next(l["url"] for l in db["listings"] if l["id"]=="k10-346")
print(curl(u)[:2])
print("in sitemap",any(u in v["unseen"] for v in load("sitemap_unseen.json").values()))

print("=== comps")
for c in db["comps"]:
 print(c.get("year"),c.get("trim"),c.get("soldPrice"),c.get("soldDate"),c.get("mileage"),c.get("source"),c.get("url"))
print("=== asking comps 1973-76")
for l in db["listings"]:
 if l.get("year") in (1973,1974,1975,1976) and l.get("model") in ("K10","K15","K1500") and l.get("priceType")=="ask":
  print(l["id"],l["year"],l["make"],l["model"],l.get("trim"),l.get("price"),l.get("location"),l.get("engine"),l.get("transmission"))

print("=== dupes")
for sec in ["listings","removed","comps"]:
 for l in db[sec]:
  b=json.dumps(l,ensure_ascii=False)
  if re.search(r"wyoming|\bWY\b|blue.?print|530\s?hp|fuel cell|tremec",b,re.I) or (l.get("year") in (1973,1975) and re.search("white",str(l.get("trim")),re.I)):
   print(sec,l.get("id"),l.get("year"),l.get("model"),l.get("trim"),l.get("price"),l.get("location"),l.get("url"))
for line in seen_lines:
 if re.search(r"wyoming|gillette|1973-chevrolet|1975-chevrolet",line,re.I):print("seen",line)
