from common import *
import time
src=load("sources.json")
todo=[]
for fn,v in src.items():
 if v["status"]==202:
   # first pages of searches plus all paginated inventory
   todo.append(fn)

def run(fn):
 v=src[fn]
 st,f,b=fetch(v["url"],timeout=20)
 if st==200:
   open(D+"/src/"+fn,"w").write(b)
   src[fn]=dict(url=v["url"],status=st,final=f,len=len(b))
 return fn,st,len(b)

# prioritize inventory pagination and first search pages
todo.sort(key=lambda f:(0 if f.startswith("pg_") else 1, 0 if f.endswith("_p1.html") else 1,f))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 res=list(ex.map(run,todo))
save("sources.json",src)
print(Counter(st for _,st,_ in res))
print(Counter((urlparse(src[f]["url"]).hostname,st) for f,st,_ in res))
