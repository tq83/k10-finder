from dupes import *
for sec in ("listings","removed","comps"):
 for l in db[sec]:
  if l.get("id")=="k10-286" or "2127955" in str(l.get("url","")):
   print(sec,json.dumps({k:v for k,v in l.items() if k not in ("imageUrls",)},ensure_ascii=False))
print("--- terms")
for term in ["HF379478","1883-MWK","4-wheelclassics","4-Wheel Classics","Caledonia","Milwaukee","midnight blue","KE140","Montana","tan and","1986 Chevrolet K10 Custom"]:
 hits=[]
 for line in seen_lines:
  if term.lower() in line.lower():hits.append("seenfile "+line[:200])
 for sec in ("listings","removed","comps"):
  for l in db[sec]:
   if term.lower() in json.dumps(l,ensure_ascii=False).lower():hits.append(brief(sec,l)[:300])
 print("===",term,len(hits))
 for h in hits[:8]:print(h)
