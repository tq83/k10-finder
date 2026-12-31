from common import *
w=open(D+"/cands/ww_11718.html").read().replace("\\/","/")
full=list(dict.fromkeys(re.findall(r'/photos/full/[a-f0-9]+/WWVA/CTP5816/[^"\s<>\\]+',w)))
th=list(dict.fromkeys(re.findall(r'/photos/thumb/[a-f0-9]+/WWVA/CTP5816/[^"\s<>\\]+',w)))
print(len(full),len(th))
paths=full[:]
for t in th:
 f=t.replace("/photos/thumb/","/photos/full/")
 if f not in paths:paths.append(f)
paths=paths[:15]
urls=["https://www.worldwidevintageautos.com"+p for p in paths]
def chk(u):
 st,f,b=fetch(u,timeout=12)
 return st
# verify first and last only via HEAD
for u in [urls[0],urls[-1]]:
 try:
  with urllib.request.urlopen(urllib.request.Request(u,method="HEAD"),timeout=12) as r:print(r.status,r.headers.get("Content-Type"),u)
 except Exception as e:print(e,u)
d=load("exec_new.json")
l=d["listings"][-1]
l["imageUrls"]=urls;l["imageUrl"]=urls[0]
l["notes"]+=" Worldwide Vintage Autos says its prices include a clear Colorado title."
save("exec_new.json",d)

# verify dealer main pages for tracked price changes? print details of changed listings
for i in ["k10-31","k10-60","k10-137","k10-229","k10-299"]:
 x=next(l for l in db["listings"] if l["id"]==i)
 print(i,x["year"],x["make"],x["model"],x["price"],x["location"],x["url"])

# check removed fourbie truck for relist by descriptive terms
x=next(l for l in db["listings"] if l["id"]=="k10-299")
print("removed",x["trim"],x["location"],x.get("notes","")[:400])

for fn in ["exec_new.json","exec_removes.json"]:
 json.load(open(D+"/"+fn))
print("valid")
