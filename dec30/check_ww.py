from dupes import *
blob="\n".join(seen_lines)+"\n"+json.dumps(db)
for term in ["11633","11606","11755","11278","10520","WWVA1976","MHM4400","MHM4417","LCC2055","CTP5483","1971-chevrolet-k-10-4x4","1883","2147916"]:
 print("====",term)
 for line in seen_lines:
  if term.lower() in line.lower():print("seenfile",line[:300])
 for sec in ("listings","removed","comps"):
  for l in db[sec]:
   if term.lower() in json.dumps(l,ensure_ascii=False).lower():print(brief(sec,l)[:350])
print("==== prev gateway")
prev=json.load(open("/workspace/k10-dashboard/dec29/gateway_rows.json"))
print("new gw", [u for u in load("gateway_rows.json") if u not in prev])
print("gone gw",[u for u in prev if u not in load("gateway_rows.json")])
