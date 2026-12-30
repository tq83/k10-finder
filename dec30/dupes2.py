from dupes import *
for sec in ("listings","removed","comps"):
 for l in db[sec]:
  b=json.dumps(l,ensure_ascii=False).lower()
  hit=False
  if l.get("year")==1987 and (l.get("make")=="GMC" or "gmc" in b):
    if any(x in b for x in ["grand rapids","81,859","81859","garage kept","82k","red"]):hit=True
  if l.get("year")==1982 and (l.get("make")=="Chevrolet" or "chevrolet" in b):
    if any(x in b for x in ["aventurine","houndstooth","rough country","green"]):hit=True
  if hit: print(brief(sec,l))
print("--- seen slugs")
for line in seen_lines:
 if re.search(r"1987.{0,15}gmc|1982.{0,15}che",line,re.I):print(line)
print("--- progress")
print(open(D+"/retry_dealers.log").read())
