from common import *
from bs4 import BeautifulSoup

out={}
for i in ["2147916","2148072"]:
 s=html.unescape(open(D+f"/cands/cc_{i}.html").read().replace("\\/","/"))
 urls=list(dict.fromkeys(re.findall(r'https://photos\.classiccars\.com/[^\s"\'<>()\\]+',s)))
 part=i[:3]+"/"+i[3:]
 own=[u for u in urls if part in u or i in u]
 print(i,"images",len(urls),"own",len(own))
 for u in own[:6]:print(u)
 out["cc_"+i]=own

s=open(D+"/cands/bat_1970.html").read()
s2=html.unescape(s.replace("\\/","/"))
urls=list(dict.fromkeys(re.findall(r'https://bringatrailer\.com/wp-content/uploads/[^\s"\'<>()\\,]+?\.(?:jpe?g|png|webp)',s2,re.I)))
print("bat",len(urls))
for u in urls[:20]:print(u)
out["bat_1970"]=urls
x=[x for x in load("bat_all.json") if x["url"].endswith("/1970-chevrolet-k10-pickup-30/")][0]
print({k:v for k,v in x.items() if k not in ("images",)})
for pat in [r'"timestamp_end"\s*:\s*"?\d+',r'"current_bid"\s*:\s*"?\d+',r'"active"\s*:\s*(?:true|false)']:
 print(pat,list(dict.fromkeys(re.findall(pat,s)))[:8])

from seg import seg
t=text(s)
for m in re.finditer(r"(?i).{0,100}(?:rust|flaw|weakness|issue|known problems).{0,150}",t[:t.find("Photo Gallery") if "Photo Gallery" in t else 10000]):
 print("note",m.group(0))
save("images_today.json",out)
