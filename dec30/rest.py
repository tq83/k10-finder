from seg import *
from detail import show
seg("cc_2147916","These trucks have become increasingly sought",limit=1800)
s=text(open(D+"/cands/cc_2147916.html").read())
i=s.find("Vehicle Description");j=s.find("Listing ID:")
print("V10 tail",s[i:j][2200:])
seg("bat_1970","Essentials",limit=1800)
seg("bat_1970","Weaknesses",limit=1500)
seg("fb_1971","Aside from those items",limit=1000)
for n in ["ww_11278","ww_10520"]:
 print("\n=====",n)
 show(D+"/cands/"+n+".html",1800)
