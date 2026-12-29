from parse_dealers import *
prev=json.load(open("/workspace/k10-runs/dec28/sitemap_unseen.json"))
prev27=json.load(open("/workspace/k10-dashboard/dec27/sitemap_unseen.json"))
old=set()
for p in (prev,prev27):
 for v in p.values():
  for u in v.get("unseen",[]): old.add(norm(u))
prevdeal=json.load(open("/workspace/k10-runs/dec28/dealer_scan.json"))
for v in prevdeal.values():
 for row in v: old.add(norm(row[2]))

cs=load("dealer_candidates.json")
print("=== current inventory pages, unseen")
for x in cs:
 if not x["known"] and not x["file"].startswith("sitemap"):
  print(x["file"],"|", "old" if norm(x["url"]) in old else "FRESH","|",x["url"],"|",x["card"][:230])
print("=== fresh sitemap entries")
c=0
for x in cs:
 if not x["known"] and x["file"].startswith("sitemap") and norm(x["url"]) not in old:
  c+=1
  if c<=180: print(x["file"],x["url"])
print("fresh sitemap count",c)
