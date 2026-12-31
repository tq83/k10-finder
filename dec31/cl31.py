from common import *
cl=load("cl_results.json")
prev={norm(x["url"]) for x in json.load(open("/workspace/k10-dashboard/dec30/cl_results.json"))["items"]}
for x in cl["items"]:
 if x["seen"] or x["known"]:continue
 t=html.unescape(x["title"])
 d=re.sub(r"[^0-9]","",x["price"] or "")
 p=int(d) if d else 0
 if p and not (15000<=p<=58000):continue
 short=re.search(r"(?<!\d)(?:'?6[7-9]|'?7\d|'?8[0-7])(?!\d)",t)
 yr=re.search(r"\b(19[6-8]\d)\b",t)
 direct=any(q in ("k10","k15","k1500","square body 4x4","squarebody") for q in x["qs"])
 classic=re.search(r"k-?10|k-?15\b|k-?1500|\bv-?10\b|square|classic|vintage|old school|chevy truck|chevy pickup|gmc truck",t,re.I)
 if re.search(r"\b(199\d|20[0-2]\d)\b",t) and not yr:continue
 if yr or (short and re.search(r"chev|gmc|truck|pickup|sierra|silverado",t,re.I)) or direct or classic:
   if re.search(r"ford|dodge|toyota|jeep|blazer|suburban",t,re.I) and not yr:continue
   print("FRESH" if norm(x["url"]) not in prev else "old",x["subs"][0],x["price"],"|",t[:110],"|",x["url"])
