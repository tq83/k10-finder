import re,html,subprocess,sys,time
sys.path.insert(0,'.')
from knownlib import norm,K,CLIDS
qs=["k10","k-10","squarebody","v10 4x4","k5 pickup","k15","v10","k1500","square body 4x4","chevy 4x4 pickup","gmc 4x4 sierra"]
res={}
for a in ["phoenix","tucson"]:
  for q in qs:
    u=f"https://{a}.craigslist.org/search/cta?query={q.replace(' ','+')}&min_price=15000&max_price=55000"
    h=subprocess.run(['curl','-sL','--max-time','25',u],capture_output=True,text=True,errors='ignore').stdout
    if len(h)<2000: print('SHORT3',a,q,len(h)); time.sleep(3); continue
    for m in re.finditer(r'<li class="cl-static-search-result" title="([^"]*)">\s*<a href="([^"]+)">(.*?)</li>',h,re.S):
        t,link,body=m.groups(); pr=re.search(r'class="price">([^<]*)',body)
        res[link]=(a,html.unescape(t),pr.group(1) if pr else '')
    time.sleep(1.5)
for link,o in res.items():
    pid=re.search(r'/([A-Za-z0-9_-]{15,}|\d{10})(?:\.html)?$',link); st='KNOWN' if (norm(link) in K or (pid and pid.group(1) in CLIDS)) else 'NEW  '
    print(st,o[0],'|',o[1],'|',o[2],'|',link)
