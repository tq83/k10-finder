from common import *
prev=json.load(open("/workspace/k10-dashboard/dec29/cc_candidates.json"))
meta=json.load(open("/workspace/k10-dashboard/dec29/cands/meta.json"))
print("prev meta",type(meta).__name__, len(meta))
pm=json.dumps(meta)
for i,x in load("cc_candidates.json").items():
 if x["known"]:continue
 u=x["url"]; t=html.unescape(x["text"])
 m=re.search(r"/(19(?:6[7-9]|7d|8[0-7]))-(chevrolet|gmc|chevy)",u)
 if not m: continue
 if re.search(r"corvette|camaro|bel-air|impala|chevelle|nova|caprice|el-camino|monte-carlo|suburban",u):continue
 if not re.search(r"k-?10|k-?15|k1500|v-?10|v1500|4x4|4wd|four.wheel|4 wheel|c-k|pickup|truck|sierra|silverado",u+" "+t,re.I):continue
 ps=re.findall(r"\$[\d,]+",t)
 p=int(ps[-1].replace("$","").replace(",","")) if ps else None
 if p and (p<15000 or p>55000):continue
 print(i,"old" if i in prev else "FRESH", "opened" if i in pm else "", u.split('/view/')[1].split('-for-sale-in')[0], u.split('-for-sale-in')[-1], "|",p,"|",t[30:210])
print("==== BAT")
from datetime import datetime,timezone,timedelta
az=timezone(timedelta(hours=-7))
for x in load("bat_all.json"):
 t=html.unescape(x.get("title",""))
 b=t+" "+x["url"]
 if not re.search(r"chevrolet|chevy|gmc",b,re.I) or not re.search(r"19(?:6[7-9]|7\d|8[0-7])",b):continue
 if not re.search(r"k-?10|k-?15|k1500|v-?10|pickup|truck|4×4|4x4|sierra|silverado",b,re.I):continue
 if re.search(r"blazer|suburban|jimmy",t,re.I):continue
 dt=x.get("timestamp_end")
 end=datetime.fromtimestamp(dt,az).isoformat() if dt and str(dt).isdigit() else dt
 if x.get("active") or (end and end>="2026-12-28"):
   print("SEEN" if norm(x["url"]) in seen else "NEW",x.get("active"),t,"|",x.get("current_bid"),"|",end,"|",x["url"])
