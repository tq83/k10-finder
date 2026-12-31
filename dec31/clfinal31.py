from common import *
cl=load("cl_results.json")
prev={norm(x["url"]) for x in json.load(open("/workspace/k10-dashboard/dec30/cl_results.json"))["items"]}
for x in cl["items"]:
 if x["seen"] or x["known"] or norm(x["url"]) in prev:continue
 t=html.unescape(x["title"])
 d=re.sub(r"[^0-9]","",x["price"] or "")
 p=int(d) if d else 0
 if p and not 15000<=p<=55000:continue
 if re.search(r"\b(?:19[89]\d|20[0-2]\d)\b",t) and not re.search(r"\b19(?:6[7-9]|7\d|8[0-7])\b",t):continue
 if re.search(r"chev|gmc|sierra|silverado|truck|pickup|classic|vintage|square|4x4",t,re.I):
  if re.search(r"ford|dodge|ram\b|toyota|jeep|nissan|subaru|honda|trailer|semi|semi-truck",t,re.I) and not re.search("chev|gmc",t,re.I):continue
  print(x["subs"][0],x["price"],"|",t[:100],"|",x["url"].split("/d/")[-1])
