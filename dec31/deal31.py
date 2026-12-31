from dealer_today import *
import difflib

print("=== small dealers")
files=["bird.html","pc.html","duc.html","fourbie.html","canyon.html","canyon_veh.html","canyon_p2.html","canyon_p3.html","bnb.html","bnb_trucks.html","bnb_inv.html","bnb_p2.html","bnb_p3.html","bnb_p4.html","bnb_p5.html","downsouth.html","sparkys.html"]
for fn in files:
 p=D+"/src/"+fn
 if not os.path.exists(p): print("missing",fn);continue
 s=open(p,errors="ignore").read();pp=P+"/src/"+fn
 o=open(pp,errors="ignore").read() if os.path.exists(pp) else ""
 print("--",fn,src.get(fn,{}).get("status"),len(s))
 so=BeautifulSoup(s,"html.parser")
 def hs(z):
  return [re.sub(r"\s+"," ",h.get_text(" ",strip=True)) for h in BeautifulSoup(z,"html.parser").find_all(["h1","h2","h3","h4","h5"]) if h.get_text(strip=True)]
 h1=hs(s);h0=hs(o)
 new=[h for h in h1 if h not in h0];gone=[h for h in h0 if h not in h1]
 if new:print(" new headings",new[:30])
 if gone:print(" gone headings",gone[:30])
 def money(z):
  return list(dict.fromkeys(m.group(0) for m in re.finditer(r"\b19(?:6[7-9]|7\d|8[0-7])\s+(?:Chevrolet|Chevy|GMC)\b.{0,150}",text(z),re.I)))
 a=set(money(o));b=money(s)
 ch=[x for x in b if x not in a]
 if ch:print(" changed mentions",ch[:12])

print("=== GR")
allgr={}
for p in [D+"/src/grauto_inv.html"]+[D+f"/src/gr_p{i}.html" for i in range(2,6)]:
 soup=BeautifulSoup(open(p).read(),"html.parser")
 for a in soup.find_all("a",href=True):
  u=urljoin("https://www.grautogallery.com",a["href"]) if not a["href"].startswith(("tel:","mailto:")) else ""
  if re.search(r"grautogallery.com/vehicles/[^/?]+/[^/?]+",u):
   allgr.setdefault(u,a)
print("GR vehicles",len(allgr))
oldgr={}
for p in [P+"/src/grauto_inv.html"]+[P+f"/src/gr_p{i}.html" for i in range(2,7)]:
 if not os.path.exists(p):continue
 for a in BeautifulSoup(open(p).read(),"html.parser").find_all("a",href=True):
  if a["href"].startswith(("tel:","mailto:")):continue
  u=urljoin("https://www.grautogallery.com",a["href"])
  if re.search(r"grautogallery.com/vehicles/[^/?]+/[^/?]+",u):oldgr.setdefault(u,a)
for u,a in allgr.items():
 if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u) and re.search(r"chev|gmc",u) and not re.search(r"corvette|camaro|chevelle|c10|c-10|c1500|c-1500|c2500|p30|nova|impala|blazer|suburban",u):
  c=card(a)
  oc=card(oldgr[u]) if u in oldgr else None
  print(" ", "KNOWN" if known(u) else "unseen",u,"|",c[:160],"" if oc==c else " CHANGED/NEW before: "+str(oc)[:160])

print("=== all source diff broader")
seenout=set()
files2={k:v["url"] for k,v in src.items() if v["status"]==200}
for k,v in load("extra.json").items():
 if v["status"]==200:files2[k]=v["url"]
def geturls(s,base):
 z=set()
 for v in re.findall(r'href=["\']([^"\']+)["\']',s)+re.findall(r"<loc>([^<]+)</loc>",s):
  try:z.add(urljoin(base,html.unescape(v)))
  except ValueError:pass
 return z
for fn,base in files2.items():
 if fn.startswith(("bat_","bj_")):continue
 p=D+"/src/"+fn;q=P+"/src/"+fn
 if not os.path.exists(p) or not os.path.exists(q):
  continue
 for u in geturls(open(p,errors="ignore").read(),base)-geturls(open(q,errors="ignore").read(),base):
  if known(u) or u in seenout:continue
  if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u) and re.search(r"chev|gmc|k-?10|k-?15|v-?10|silverado|sierra",u,re.I):
   if re.search(r"corvette|camaro|chevelle|impala|suburban|blazer|el-camino|jimmy|bel-air|malibu|nova|caprice|monte-carlo",u,re.I):continue
   seenout.add(u);print("new link",fn,u)
