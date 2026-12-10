import re,subprocess,sys,concurrent.futures as cf
sys.path.insert(0,'.')
from knownlib import norm,K
pages=["https://www.hagerty.com/marketplace/search?q="+q for q in ["k10","k20","k15","k1500","square%20body","squarebody","gmc%20sierra","gmc%20k15","chevrolet%20pickup%204x4","v10","cheyenne","silverado%201987","scottsdale%20k10"]]+["https://www.hagerty.com/marketplace/"+p for p in ["chevrolet/k10","chevrolet/k20","gmc/k15","gmc/k1500","gmc/sierra","chevrolet/c10","chevrolet/k5"]]
def go(u):
    s=subprocess.run(['curl','-sL','--max-time','30',u],capture_output=True,text=True,errors='ignore').stdout
    return u,len(s),set(re.findall(r'marketplace/(?:auction|classified)/[0-9]{4}-[A-Za-z0-9-]+/[A-Za-z0-9-]+',s))
allp=set()
with cf.ThreadPoolExecutor(6) as ex:
    for u,n,l in ex.map(go,pages): print(n,len(l),u); allp|=l
open('hag_links.txt','w').write('\n'.join(sorted(allp)))
old=set(open('../dec9/hag_links.txt').read().split())|set(open('../dec9/hag_raw.txt').read().split())
for l in sorted(allp):
    y=int(l.split('/')[2][:4])
    if 1967<=y<=1987 and re.search(r'(?i)chev|gmc',l):
        u='https://www.hagerty.com/'+l
        print('KNOWN' if norm(u) in K else ('OLD  ' if l in old else 'NEW  '),u)
