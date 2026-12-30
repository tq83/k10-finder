from parse_dealers import *

maps=[
("hagerty","https://www.hagerty.com/marketplace/server-sitemap.xml"),
("fourbie1","https://fourbieexchange.com/sitemap/listings-1.xml"),
("fourbie2","https://fourbieexchange.com/sitemap/listings-2.xml"),
("fourbie3","https://fourbieexchange.com/sitemap/listings-3.xml"),
("ccd","https://www.classiccardeals.com/sitemaps/classiccardeals/sitemap.xml.gz"),
("streetside","https://www.streetsideclassics.com/sitemaps/streetside/sitemap.xml.gz"),
("unique","https://www.uniquemankato.com/sitemaps/mankato_mankato/sitemap.xml.gz"),
("grauto","https://grautogallery.com/sitemaps/ag/sitemap.xml.gz"),
("volo","https://www.volocars.com/sitemaps/volo/sitemap.xml.gz"),
("vanguard","https://www.vanguardmotorsales.com/sitemaps/vanguard/sitemap.xml.gz"),
]
def get(kv):
 n,u=kv
 return n,fetch(u,timeout=30)
recent=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
 for n,(st,f,b) in ex.map(get,maps):
  print("==",n,st,len(b))
  entries=re.findall(r"<url>(.*?)</url>",b,re.S)
  for e in entries:
   lm=re.search(r"<lastmod>([^<]+)",e)
   loc=re.search(r"<loc>([^<]+)",e)
   if not loc:continue
   u=html.unescape(loc.group(1))
   date=lm.group(1) if lm else ""
   t=u.lower()
   if not re.search(r"19(?:6[7-9]|7\d|8[0-7])",t):continue
   if not re.search(r"chevrolet|chevy|gmc",t):continue
   if known(u) or "/sold" in t:continue
   if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el-camino|nova|impala|monte-carlo|malibu|caprice|-rwd",t):continue
   if date[:10]>="2026-12-26":
     recent.append((date,n,u))
for x in sorted(recent,reverse=True):
 print(x[0][:16],x[1],x[2])
save("recent_sm.json",recent)
