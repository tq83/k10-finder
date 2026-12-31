from common import *
os.makedirs(D+"/src",exist_ok=True)
prev=json.load(open("/workspace/k10-dashboard/dec30/sources.json"))
items={a:v["url"] for a,v in prev.items()}

def run(kv):
 a,b=kv
 st,final,body=fetch(b,timeout=25)
 open(D+"/src/"+a,"w").write(body)
 return a,dict(url=b,status=st,final=final,len=len(body))

with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
 res=dict(ex.map(run,list(items.items())))
save("sources.json",res)
print("total",len(res),Counter(v["status"] for v in res.values()))
c=Counter((urlparse(v["url"]).hostname,v["status"]) for v in res.values())
for k,v in sorted(c.items(),key=str): print(k,v)
