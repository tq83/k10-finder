from common import *
import contextlib,io,runpy
with contextlib.redirect_stdout(io.StringIO()):
 runpy.run_path(D+"/cc_scan.py")
cur=load("cc_candidates.json")
prev=json.load(open("/workspace/k10-dashboard/dec30/cc_candidates.json"))
print("current",len(cur),"prev",len(prev))
def price(t):
 m=re.findall(r"\$\s?([\d,]+)",t)
 return int(m[-1].replace(",","")) if m else None
for i,x in cur.items():
 t=html.unescape(x["text"])
 if i in prev:
   a,b=price(prev[i]["text"]),price(t)
   if a!=b: print("PRICE",i,a,"->",b,x["url"],"|",t[-100:])
   continue
 p=price(t)
 if re.search(r"corvette|camaro|chevelle|impala|caprice|s10|suburban|nova",x["url"],re.I) and not re.search("k-?10",x["url"],re.I):continue
 print("FRESH", "known" if x["known"] else "unseen",i,x["url"],"|",t[:420])
for i in cur:
 x=cur[i]
 if not x["known"] and i in prev:
  pass
print("=== all unseen relevant in range")
for i,x in cur.items():
 if x["known"]:continue
 t=html.unescape(x["text"]);p=price(t)
 blob=x["url"]+" "+t
 if not re.search(r"19(?:6[7-9]|7\d|8[0-7])",blob):continue
 if not re.search(r"k-?10|k-?15|k1500|v-?10|v1500|4x4|4wd|four.wheel",blob,re.I):continue
 if p and not 18000<=p<=55000:continue
 print(i,"previous" if i in prev else "fresh",x["url"],"|",t[:300])
s=open("/workspace/k10-dashboard/dec30/src/cc2_kw.html").read()
print("=== keyword hints")
for pat in [r'<input[^>]*>',r'<form[^>]*>']:
 print([m for m in re.findall(pat,s) if "search" in m.lower() or "key" in m.lower() or "q" == m][:20])
print(list(dict.fromkeys(re.findall(r'href="([^"]*[?&]p=2[^"]*)"',s)))[:10])
