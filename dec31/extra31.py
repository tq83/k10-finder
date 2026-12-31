from common import *
tasks={
"cc2_k10.html":"https://classiccars.com/listings/find/1973-1987/chevrolet/k-10?ps=60&s=datelisted",
"cc2_early.html":"https://classiccars.com/listings/find/1967-1972/chevrolet/k-10?ps=60&s=datelisted",
"cc2_gmc.html":"https://classiccars.com/listings/find/1973-1987/gmc/k1500?ps=60&s=datelisted",
"cc2_gmcearly.html":"https://classiccars.com/listings/find/1967-1972/gmc/k1500?ps=60&s=datelisted",
"cc2_sierra.html":"https://classiccars.com/listings/find/1973-1987/gmc/sierra-1500?ps=60&s=datelisted",
"cc2_v10.html":"https://classiccars.com/listings/find/1987/chevrolet?ps=60&s=datelisted",
"fourbie_sm4.xml":"https://fourbieexchange.com/sitemap/listings-4.xml",
}
for p in range(2,8):
 tasks[f"gr_p{p}.html"]=f"https://www.grautogallery.com/vehicles?page={p}"

def run(kv):
 k,u=kv
 st,f,b=curl(u)
 open(D+"/src/"+k,"w").write(b)
 return k,dict(status=st,url=u,final=f,len=len(b))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 res=dict(ex.map(run,tasks.items()))
save("extra31.json",res)
for k,v in res.items():print(k,v["status"],v["len"])

print("=== dealer diff")
