from common import *
import glob
total=0
rows=[]
knownblob="\n".join(seen_lines)+"\n"+json.dumps([{k:l.get(k) for k in ("url","notes","redFlags")} for sec in ("listings","removed","comps") for l in db[sec]])
for p in sorted(glob.glob(D+"/src/gw_sitemap-*")):
 s=open(p).read()
 locs=re.findall(r"<loc>([^<]+)</loc>",s)
 total+=len(locs)
 for u in locs:
  t=u.lower()
  if re.search(r"19(?:6[7-9]|7\d|8[0-7])",t) and re.search(r"chevrolet|chevy|gmc",t):
   if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el-camino|nova|impala|monte-carlo|malibu|caprice|bel-air|g20|vandura|van-",t):continue
   rows.append(u)
print("gateway total",total,"truckish",len(rows))
for u in rows:
 if norm(u) not in seen:
   print("NEW",u)
print("known",sum(norm(u) in seen for u in rows))
save("gateway_rows.json",rows)

for fn in ["canyon_p3.html","canyon_p2.html"]:
 t=text(open(D+"/src/"+fn).read())
 print("==",fn)
 print(re.findall(r"\b(?:19|20)\d\d\s+(?:Chevrolet|GMC|Chevy)\b.{0,140}",t,re.I))
