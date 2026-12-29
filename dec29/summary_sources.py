from common import *
s=load("sources.json")
c=Counter()
for a,v in s.items():
 c[(urlparse(v["url"]).hostname,v["status"])]+=1
for k,v in sorted(c.items(),key=str): print(k,v)
for a in ["cc_k10.html","bj_k10.json","davis4x4.html","s_grautogallery_k10_p1.html"]:
 print(a,repr(open(D+"/src/"+a).read()[:200]))
print("--- sitemaps")
for line in open(D+"/sitemaps.log"):
 if not line.startswith(" "): print(line.rstrip())
print("--- cl")
for line in open(D+"/cl_scan.log"):
 if not line.startswith("["): print(line.rstrip())
