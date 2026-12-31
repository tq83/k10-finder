from common import *
from bs4 import BeautifulSoup
for fn in ["canyon.html","canyon_veh.html","canyon_p2.html","canyon_p3.html","downsouth.html","bird.html","pc.html","duc.html"]:
 t=text(open(D+"/src/"+fn).read())
 hits=list(dict.fromkeys(m.group(0) for m in re.finditer(r"19(?:6[7-9]|7\d|8[0-7])\s+(?:Chevrolet|Chevy|GMC)\b.{0,100}",t,re.I)))
 hits=[h for h in hits if re.search(r"k-?10|k-?15|v-?10|v1500|k1500|4x4|4×4|4wd|sierra",h,re.I)]
 pages=sorted(set(re.findall(r'[?&]page=(\d+)',open(D+"/src/"+fn).read())))
 print(fn,"pages",pages,"truck mentions",len(hits))
 if fn.startswith("canyon") or fn in ("downsouth","bird","pc"):
  for h in hits[:10]:print(" ",h)
s=text(open(D+"/pages/k10-105.html").read())
i=s.find("All-in price")
print("105:",s[max(0,i-200):i+350])
l=next(l for l in db["listings"] if l["id"]=="k10-285")
print("285",l["year"],l["make"],l["model"],l["location"])
print("total tracked",len(db["listings"]))
