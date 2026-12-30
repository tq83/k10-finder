from common import *
from bs4 import BeautifulSoup
s=open(D+"/src/davis_sq.html").read()
i=s.find("1987 CHEVROLET V-10")
print("index",i)
seg=s[max(0,i-2500):i+5000]
urls=list(dict.fromkeys(re.findall(r'''(?:href|src|data-src|data-href|onclick)=["']([^"']+)''',seg)))
for u in urls:print(u)
print("--- tracked davis")
for l in db["listings"]:
 if "davis" in l["url"]:print(l["id"],l["url"])
