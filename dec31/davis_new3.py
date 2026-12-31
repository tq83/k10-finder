from open_cands import *
from detail import show
from dupes import brief
u="https://www.davisautosales.com/windowsticker/vehicle/1275298/1987_CHEVROLET_V-10"
r=extract("davis_87v10",u)
meta=load("cands/meta.json");meta["davis_87v10"]=r;save("cands/meta.json",meta)
print(r["status"],r["final"])
show(D+"/cands/davis_87v10.html",5500)
for term in ["1GCEV14K7HJ142893"]:
 for line in seen_lines:
  if term.lower() in line.lower():print("seen",line)
 for sec in ("listings","removed","comps"):
  for l in db[sec]:
   if term.lower() in json.dumps(l).lower():print(brief(sec,l))
