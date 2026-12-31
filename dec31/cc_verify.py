from common import *
for r in load("upkeep_web.json"):
 if r["status"]!=200:continue
 s=open(D+"/pages/"+r["id"]+".html").read()
 t=text(s)
 ms=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,60}(?:\bSOLD\b|\bSold\b|no longer available|Sale Pending|sale pending).{0,60}",t)))
 if ms:print(r["id"],ms[:5])
for i in [46]: pass
print("--- web files")
import glob
for p in glob.glob(D+"/wf_k10-*.md"):
 t=re.sub(r"\s+"," ",open(p).read())
 ms=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,60}(?:\bSOLD\b|no longer available|This vehicle has sold|Sale Pending).{0,60}",t)))
 if ms:print(os.path.basename(p),ms[:5])
