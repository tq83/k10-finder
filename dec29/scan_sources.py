from common import *
os.makedirs(D+"/src",exist_ok=True)
prev="/workspace/k10-runs/dec28/"
items={}
for n in [1,2,3,5,6,8]:
 for line in open(prev+f"urls{n}.txt"):
  if not line.strip(): continue
  a,b=line.strip().split(" ",1)
  if any(x in b for x in ["classic.com/","hemmings.com","ebay.com","carsandbids","facebook.com"]): continue
  if n==3 and a.startswith("pg_ccd_"): continue
  items[a]=b

extra={
 "cc_k15.html":"https://classiccars.com/listings/find/1973-1987/gmc/k15?sort=newest",
 "cc_sierra.html":"https://classiccars.com/listings/find/1973-1987/gmc/sierra?sort=newest",
 "cc_gmc6772.html":"https://classiccars.com/listings/find/1967-1972/gmc/k1500?sort=newest",
 "cc_k10_p2.html":"https://classiccars.com/listings/find/1973-1987/chevrolet/k10?sort=newest&page=2",
 "cc_silverado.html":"https://classiccars.com/listings/find/1973-1987/chevrolet/silverado?sort=newest",
 "hag_v10.html":"https://www.hagerty.com/marketplace/search?make=Chevrolet&model=V10",
 "hag_k15.html":"https://www.hagerty.com/marketplace/search?make=GMC&model=K15",
 "hag_chevy.html":"https://www.hagerty.com/marketplace/search?make=Chevrolet",
 "hag_gmc_all.html":"https://www.hagerty.com/marketplace/search?make=GMC",
 "fourbie_sm4.xml":"https://fourbieexchange.com/sitemap/listings-4.xml",
 "ww_sm.xml":"https://www.worldwidevintageautos.com/sitemap.xml",
 "bj_p2.json":"https://www.barrett-jackson.com/api/docket?page=2&type=vehicle&size=100&slug=2027-scottsdale&q=gmc",
}
for i,q in enumerate(["1970 chevrolet","1971 chevrolet","1972 chevrolet","1969 chevrolet","1973 chevrolet","1974 chevrolet","1975 chevrolet","1976 chevrolet","1977 chevrolet","1978 chevrolet","1979 chevrolet","1980 chevrolet","1981 chevrolet","1982 chevrolet","1983 chevrolet","1984 chevrolet","1985 chevrolet","1986 chevrolet","1987 chevrolet","1967 chevrolet","1968 chevrolet","square","4x4","k15","v10","k1500"]):
 extra[f"bj_q{i}.json"]="https://www.barrett-jackson.com/api/docket?page=1&type=vehicle&size=100&slug=2027-scottsdale&q="+urllib.parse.quote(q)
for i in range(1,25):
 extra[f"bj_all_{i}.json"]=f"https://www.barrett-jackson.com/api/docket?page={i}&type=vehicle&size=100&slug=2027-scottsdale"
items.update(extra)

def run(kv):
 a,b=kv
 st,final,body=fetch(b,timeout=25)
 if st!=200 and st not in (404,410):
   st2,f2,b2=curl(b,timeout=20)
   if st2==200: st,final,body=st2,f2,b2
 open(D+"/src/"+a,"w").write(body)
 return a,dict(url=b,status=st,final=final,len=len(body))

with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
 res=dict(ex.map(run,list(items.items())))
save("sources.json",res)
print("total",len(res),Counter(v["status"] for v in res.values()))
for a,v in res.items():
 if v["status"]!=200 or v["len"]<5000 or not a.startswith(("pg_","s_")):
   print(a,v["status"],v["len"],v["final"] if v["final"]!=v["url"] else "")
