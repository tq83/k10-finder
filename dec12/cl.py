import re,html,subprocess,concurrent.futures as cf,sys
sys.path.insert(0,'.')
from knownlib import norm,K,CLIDS
areas="phoenix tucson flagstaff prescott showlow sierravista yuma mohave lasvegas albuquerque santafe lascruces farmington elpaso sandiego inlandempire losangeles orangecounty palmsprings bakersfield imperial stgeorge saltlakecity provo denver cosprings reno".split()
qs=["k10","k-10","squarebody","v10 4x4","k5 pickup","k15","v10","k1500","square body 4x4","chevy 4x4 pickup","gmc 4x4 sierra"]
def go(a,q):
    u=f"https://{a}.craigslist.org/search/cta?query={q.replace(' ','+')}&min_price=15000&max_price=55000"
    h=subprocess.run(['curl','-sL','--max-time','25',u],capture_output=True,text=True,errors='ignore').stdout
    out=[]
    for m in re.finditer(r'<li class="cl-static-search-result" title="([^"]*)">\s*<a href="([^"]+)">(.*?)</li>',h,re.S):
        t,link,body=m.groups()
        pr=re.search(r'class="price">([^<]*)',body); loc=re.search(r'class="location">\s*([^<]*)',body)
        out.append((a,html.unescape(t),link,pr.group(1) if pr else '',loc.group(1).strip() if loc else ''))
    return a,q,len(h),out
res={}
with cf.ThreadPoolExecutor(8) as ex:
    for a,q,n,out in ex.map(lambda x:go(*x),[(a,q) for a in areas for q in qs]):
        if n<2000: print('SHORT',a,q,n)
        for o in out: res[o[2]]=o
for link,o in sorted(res.items(),key=lambda x:x[1][0]):
    pid=re.search(r'/(\d{10})\.html',link); st='KNOWN' if (norm(link) in K or (pid and pid.group(1) in CLIDS)) else 'NEW  '
    print(st,o[0],'|',o[1],'|',o[3],'|',o[4],'|',link)
