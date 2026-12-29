from common import *
from bs4 import BeautifulSoup

tasks={
"sparkys_cars.html":"https://sparkysmachines.com/our-cars/",
"canyon_chevy.html":"https://www.canyonstateclassics.com/vehicles?q%5Bmake_eq%5D=Chevrolet",
"canyon_gmc.html":"https://www.canyonstateclassics.com/vehicles?q%5Bmake_eq%5D=GMC",
"canyon_p3.html":"https://www.canyonstateclassics.com/vehicles?page=3",
"gateway_sm_vdp.txt":"https://www.gatewayclassiccars.com/sitemap.xml",
}
st,_,idx=fetch("https://www.gatewayclassiccars.com/sitemap.xml")
subs=re.findall(r"<loc>([^<]+)</loc>",idx)
print("GW subs",len(subs))
for s in subs:
 if re.search(r"vdp|vehicle|inventory|scottsdale",s,re.I):
   tasks["gw_"+s.rsplit("/",1)[-1]]=s

# inspect pagination on dealer pages
for fn in ["grauto_inv.html","fastlane_inv.html","unique_inv.html","vanguard_inv.html","streetside_inv.html","ccd_inv.html","volo_inv.html","bird.html","duc.html","pc.html"]:
 s=open(D+"/src/"+fn).read()
 t=text(s)
 pag=list(dict.fromkeys(html.unescape(x) for x in re.findall(r'href="([^"]*(?:page=|/page/|[?&]p=)[^"]*)"',s)))
 counts=list(dict.fromkeys(m.group(0) for m in re.finditer(r"(?i)(?:showing\s+\d+.{0,60}|\d[\d,]*\s+(?:vehicles|results|cars|listings)(?:\s+found)?)",t)))[:4]
 print(fn,"|",counts,"|",pag[:8])

del tasks["gateway_sm_vdp.txt"]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 res=list(ex.map(lambda kv:(kv[0],fetch(kv[1])),tasks.items()))
extra={}
for k,(st,f,b) in res:
 open(D+"/src/"+k,"w").write(b)
 extra[k]=dict(status=st,url=tasks[k],final=f,len=len(b))
 print("FETCH",k,st,len(b))
save("extra.json",extra)
