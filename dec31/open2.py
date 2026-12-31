from open_cands import *
urls={
"gr_bw4575":"https://www.grautogallery.com/vehicles/bw4575/1986-chevrolet-k-10",
"gr_b6920":"https://www.grautogallery.com/vehicles/b6920-j/1987-gmc-high-sierra-1500",
}
meta=load("cands/meta.json")
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for r in ex.map(lambda kv:extract(*kv),urls.items()):
   meta[r["name"]]=r
   print("=====",r["name"],r["status"],r["title"],r["final"])
save("cands/meta.json",meta)
from detail import show
for k in urls:show(D+"/cands/"+k+".html",1800)
