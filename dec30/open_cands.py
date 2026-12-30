from common import *
from bs4 import BeautifulSoup
os.makedirs(D+"/cands",exist_ok=True)

def extract(name,u):
 p=f"{D}/cands/{name}.html"
 meta=load("cands/meta.json") if os.path.exists(D+"/cands/meta.json") else {}
 if not os.path.exists(p) or name not in meta:
   st,final,body=fetch(u)
   open(p,"w").write(body)
 else:
   st=meta[name]["status"]; final=meta[name]["final"]; body=open(p).read()
 soup=BeautifulSoup(body,"html.parser")
 title=soup.title.get_text(" ",strip=True) if soup.title else ""
 ld=[]
 for sc in soup.find_all("script",type="application/ld+json"):
   try: ld.append(json.loads(sc.string or sc.get_text()))
   except Exception: pass
 return dict(name=name,url=u,status=st,final=final,title=title,ld=ld)

if __name__=="__main__":
 urls={
 "cl_boulder":"https://www.craigslist.org/view/d/boulder-city-1968-chevy-pickup-obo/hE2jZe6wcr8mh2pF5txBma",
 "cl_fountain":"https://www.craigslist.org/view/d/fountain-hills-1981-chevrolet-short-bed/w8PcJxDazWWA1E9maFsDZr",
 "cl_roseville":"https://www.craigslist.org/view/d/roseville-1978-chevrolet-k-10-classic/aeRVW8sbaTRvsy2atMwLYU",
 "ww_11606":"https://www.worldwidevintageautos.com/vehicles/11606/1980-chevrolet-silverado-k10",
 "ww_11718":"https://www.worldwidevintageautos.com/vehicles/11718/1972-gmc-k1500",
 "ww_11755":"https://www.worldwidevintageautos.com/vehicles/11755/1972-gmc-1500",
 "ww_11633":"https://www.worldwidevintageautos.com/vehicles/11633/1969-gmc-k10",
 "ww_11278":"https://www.worldwidevintageautos.com/vehicles/11278/1986-gmc-sierra",
 "fb_87gmc":"https://www.fourbieexchange.com/listing/1987-gmc-rv-1500-series-v1500",
 "ccd_1978":"https://www.classiccardeals.com/vehicles/ams49876/1978-chevrolet-c-k-10-silverado-4wd",
 }
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
  res=list(ex.map(lambda kv:extract(*kv),urls.items()))
 save("cands/meta.json",{r["name"]:r for r in res})
 for r in res:
  t=text(open(f"{D}/cands/{r['name']}.html").read())
  print("=====",r["name"],r["status"],r["final"],r["title"])
  print(t[:2400])
