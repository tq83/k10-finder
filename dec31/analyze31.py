from parse_dealers import *
prev=json.load(open("/workspace/k10-dashboard/dec29/sitemap_unseen.json"))
# previous day's sitemap results
prev=json.load(open("/workspace/k10-dashboard/dec30/sitemap_unseen.json"))
cur=load("sitemap_unseen.json")
print("=== sitemap changes")
for n,v in cur.items():
 p=prev.get(n,{})
 ps=set(norm(u) for u in p.get("unseen",[]))
 new=[u for u in v["unseen"] if norm(u) not in ps and not known(u)]
 gone=[u for u in p.get("unseen",[]) if norm(u) not in set(norm(x) for x in v["unseen"])]
 print(n,"hits",v["hits"],"prev",p.get("hits"),"locs",v["locs"],p.get("locs"),"new",len(new))
 for u in new: print("  ",u)
