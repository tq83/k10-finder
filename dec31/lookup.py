from parse_dealers import *
import glob

for host in ["grautogallery.com","fastlanecars.com"]:
 print("=== known",host)
 allu=[]
 for l in seen_lines:
  allu += [("seenfile",u,None) for u in re.findall(r"https?://\S+",l)]
 for sec in ("listings","removed","comps"):
  for x in db[sec]:
   if x.get("url"):allu.append((sec,x["url"],x))
 for sec,u,x in allu:
  if host in u:
   if x:print(sec,x.get("id"),x.get("year"),x.get("make"),x.get("model"),x.get("price",x.get("lastPrice")),x.get("mileage"),u)
   else:print(sec,u)

print("=== gr unmatched context")
s=open(D+"/wf_gr_p3.md").read()
i=s.find("LS Powered")
print(s[i-150:i+1800])
for p in glob.glob("/workspace/k10-runs/dec28/pages/*grauto*.html")+glob.glob("/workspace/k10-dashboard/dec27/*grauto*"):
 b=open(p,errors="ignore").read()
 j=b.find("LS Powered")
 if j>=0:
   seg=b[max(0,j-3000):j+3000]
   print(p,list(dict.fromkeys(re.findall(r'[^"\s]*?/vehicles/[^"\s]+',seg)))[:15])

print("=== fastlane sitemap")
st,_,b=fetch("https://www.fastlanecars.com/sitemaps/fastlane/sitemap.xml.gz")
for u in re.findall(r"<loc>([^<]+)</loc>",b):
 if "1983-chevrolet-k" in u:print(u,"SEEN" if known(u) else "NEW")
