from parse_dealers import *
prev=json.load(open("/workspace/k10-runs/dec28/sitemap_unseen.json"))
cur=load("sitemap_unseen.json")
for name,v in cur.items():
 old={norm(u) for u in prev.get(name,{}).get("unseen",[])}
 new=[u for u in v["unseen"] if norm(u) not in old]
 gone=[u for u in prev.get(name,{}).get("unseen",[]) if norm(u) not in {norm(z) for z in v["unseen"]}]
 print(name,"new since dec28:",len(new),"disappeared:",len(gone))
 for u in new[:40]:print("  ",u)

print("--- source page vehicle counts")
src=load("sources.json")
for fn,v in src.items():
 if v["status"]!=200:continue
 s=open(D+"/src/"+fn).read()
 links=set(re.findall(r'href="([^"]*(?:/vehicles/|/inventory/|/auto-sales/vehicles/)[^"]+)"',s))
 det=[l for l in links if re.search(r"19\d\d",l)]
 if det or fn.startswith("grauto"):
   print(fn,len(det))
