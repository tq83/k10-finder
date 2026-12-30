from parse_dealers import *
import glob
cs=load("dealer_candidates.json")
prev={norm(x["url"]) for x in json.load(open("/workspace/k10-dashboard/dec29/dealer_candidates.json"))}
for v in json.load(open("/workspace/k10-dashboard/dec29/sitemap_unseen.json")).values():
 for u in v.get("unseen",[]):prev.add(norm(u))
seenblob="\n".join(seen_lines)+"\n"+json.dumps(db)
print("=== current inventory pages, unseen")
for x in cs:
 if not x["known"] and not x["file"].startswith("sitemap"):
  print(x["file"],"|","old" if norm(x["url"]) in prev else "FRESH","|",x["url"],"|",x["card"][:200])
print("=== fresh sitemap entries")
n=0
for x in cs:
 if not x["known"] and x["file"].startswith("sitemap") and norm(x["url"]) not in prev:
  n+=1
  print(x["file"],x["url"])
print("fresh sitemap count",n)
