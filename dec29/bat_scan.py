from common import *
allitems={}
data_summary=[]
for fn in sorted(os.listdir(D+"/src")):
 if not fn.startswith("bat_"): continue
 s=open(D+"/src/"+fn).read()
 for m in re.finditer(r"var\s+(\w+)\s*=\s*",s):
  start=m.end()
  if start>=len(s) or s[start] not in "{[": continue
  try: obj,end=json.JSONDecoder().raw_decode(s[start:])
  except Exception: continue
  if isinstance(obj,dict):
   print(fn,m.group(1),{k:(len(v) if isinstance(v,(list,dict)) else v) for k,v in obj.items() if not isinstance(v,str) or len(v)<80})
  else: print(fn,m.group(1),"list",len(obj))
  def walk(o):
   if isinstance(o,dict):
    if "url" in o and "title" in o and ("current_bid" in o or "active" in o):
      allitems.setdefault(o["url"],dict(o,_file=fn,_var=m.group(1)))
    for v in o.values(): walk(v)
   elif isinstance(o,list):
    for v in o: walk(v)
  walk(obj)
save("bat_all.json",list(allitems.values()))
print("items",len(allitems))
for u,x in allitems.items():
 t=html.unescape(x.get("title",""))
 if re.search(r"chevrolet|chevy|gmc",t,re.I):
  print("SEEN" if norm(u) in seen else "NEW",x.get("active"),x.get("year"),t,"|",x.get("current_bid"),"|",x.get("country"),"|",u)
if allitems:
 x=next(iter(allitems.values()))
 print({k:v for k,v in x.items() if "flag" not in k})
