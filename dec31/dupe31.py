from common import *
import sys

def find(patterns, limit=30):
 pats=[re.compile(p,re.I) for p in patterns]
 n=0
 for sec in ("listings","removed","comps"):
  for x in db[sec]:
   b=json.dumps({k:v for k,v in x.items() if k not in ("imageUrls","imageUrl")},ensure_ascii=False)
   if all(p.search(b) for p in pats):
    print(sec,x.get("id"),x.get("year"),x.get("make"),x.get("model"),x.get("trim"),"|",x.get("price",x.get("soldPrice")),"|",x.get("mileage"),x.get("mileageNote"),"|",x.get("location"),"|",x.get("url"),"\n   ",str(x.get("notes",""))[:350],"|",str(x.get("redFlags",""))[:200])
    n+=1
    if n>=limit:return
 for l in seen_lines:
  if all(p.search(l) for p in pats):
   print("seen:",l)
