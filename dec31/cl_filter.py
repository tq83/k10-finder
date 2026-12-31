from common import *
d=load("cl_results.json")
prev=json.load(open("/workspace/k10-runs/dec28/cl_results.json"))
prevurls={norm(x["url"]) for x in prev["items"]}
out=[]
for x in d["items"]:
 if x["seen"] or x["known"] or norm(x["url"]) in seen:continue
 t=html.unescape(x["title"])
 b=(t+" "+x["url"]).lower()
 yrs=[int(y) for y in re.findall(r"(?<!\d)(19[5-9]\d|20[0-2]\d)(?!\d)",t)]
 short=re.search(r"(?:^|[\s'’])(?:')?(6[7-9]|7\d|8[0-7])\s*(?:chevy|chevrolet|gmc|k10|k-10|k15|k1500|silverado|sierra)",t,re.I)
 valid=any(1967<=y<=1987 for y in yrs) or bool(short)
 if not valid:
   # include undated explicit k series
   if not yrs and re.search(r"k-?10|k-?1500|k-?15|v-?10|square\s?body",b):
      valid=True
   else: continue
 if re.search(r"\b(ford|f150|f-150|f250|dodge|ram|toyota|nissan|datsun|jeep|international|ih|scout|honda|porsche|ferrari|lamborghini|audi|bmw|mustang|camaro|corvette|chevelle|blazer|suburban|jimmy|el camino|impala|nova|malibu|monte carlo|caprice)\b",t,re.I) and not re.search(r"\b(k-?10|k-?1500|k-?15|v-?10)\b",t,re.I):continue
 if not re.search(r"chevrolet|chevy|gmc|k-?10|k-?1500|k-?15|v-?10|silverado|sierra|scottsdale|cheyenne|square",b):continue
 x["prev"]=norm(x["url"]) in prevurls
 out.append(x)
save("cl_candidates.json",out)
for x in sorted(out,key=lambda z:(z["prev"],z["title"])):
 print("prev" if x["prev"] else "FRESH",x["price"],"|",html.unescape(x["title"])[:150],"|",x["loc"],"|",",".join(x["subs"][:2]),"|",x["url"])
print("count",len(out))
