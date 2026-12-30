from common import *
cl=load("cl_results.json")
prev=json.load(open("/workspace/k10-dashboard/dec29/cl_results.json"))
pset={norm(x["url"]) for x in prev["items"]}
print("errors",cl["errors"][:20],len(cl["errors"]),"items",len(cl["items"]))
for x in cl["items"]:
 if x["seen"] or x["known"]:continue
 t=html.unescape(x["title"])
 yr=re.search(r"\b(19\d\d)\b",t)
 y=int(yr.group(1)) if yr else None
 if y and not 1967<=y<=1987:continue
 if re.search(r"\b(20[0-2]\d)\b",t) and not y:continue
 if re.search(r"ford|f-?150|f-?250|dodge|ram\b|toyota|jeep|nissan|datsun|blazer|suburban|camaro|corvette|s10|s-10|malibu|impala|chevelle|caprice|el camino|honda|bmw|tesla",t,re.I) and not re.search(r"k-?10|k-?15|v-?10",t,re.I):continue
 d=re.sub(r"[^0-9]","",x["price"] or "")
 p=int(d) if d else 0
 if p and (p<16000 or p>55000):continue
 fresh=norm(x["url"]) not in pset
 strict=re.search(r"k-?10|k-?15|k1500|v-?10|v1500|square|4x4|4wd|4×4",t,re.I)
 if not fresh and not strict:continue
 print("FRESH" if fresh else "old",x["subs"][0],x["price"],"|",t,"|",x["loc"],"|",x["url"],"|",",".join(x["qs"]))
