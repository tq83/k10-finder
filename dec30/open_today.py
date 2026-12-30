from open_cands import *
from detail import show
urls={
"fb_1986":"https://fourbieexchange.com/listing/1986-chevrolet-k10-3",
"cl_camarillo":"https://www.craigslist.org/view/d/camarillo-1977-chevy-x/p3qGXrfuNm", 
}
urls.pop("cl_camarillo")
for x in load("cl_results.json")["items"]:
 if "camarillo-1977-chevy" in x["url"] or "albuquerque-factory-lifted" in x["url"]:
  urls["cl_camarillo" if "camarillo" in x["url"] else "cl_abq"]=x["url"]
meta=load("cands/meta.json")
for k,u in urls.items():
 meta[k]=extract(k,u)
 print("\n=====",k,meta[k]["status"],meta[k]["url"],"SEEN" if norm(meta[k]["url"]) in seen else "")
 show(D+"/cands/"+k+".html",1800)
save("cands/meta.json",meta)
