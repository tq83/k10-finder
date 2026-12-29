from parse_dealers import *

for fn in ["bird.html","duc.html","pc.html","bnb_inv.html","fourbie.html","fourbie_sm4.xml"]:
 s=open(D+"/src/"+fn).read()
 t=text(s)
 print("\n=====",fn,len(s),"title:",(re.search(r"<title[^>]*>(.*?)</title>",s,re.S|re.I) or [None,""])[1])

for fn in ["bird.html","duc.html"]:
 s=open(D+"/src/"+fn).read()
 t=text(s)
 print("\n=====",fn)
 print(t[:3500])

print("\n===== sitemap truck-like comps of hagerty")
sm=load("sitemap_unseen.json")
for u in sm["hagerty"]["unseen"]:
 print(u)
