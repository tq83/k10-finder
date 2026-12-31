from common import *
res={}
for p in range(2,9):
 u=f"https://www.grautogallery.com/vehicles?page={p}"
 st,f,b=fetch(u)
 open(D+f"/src/gr_p{p}.html","w").write(b)
 res[p]=st
 print(p,st,len(b),len(set(re.findall(r'/vehicles/[^/"?]+/[^"?.]+',b))))
