import re,subprocess,sys,concurrent.futures as cf
sys.path.insert(0,'.')
from knownlib import norm,K
def get(u):
    return subprocess.run(['curl','-sL','--max-time','40',u],capture_output=True,text=True,errors='ignore').stdout
bnb=[f'https://www.bnbautosales.com/inventory/page/{i}' if i>1 else 'https://www.bnbautosales.com/inventory' for i in range(1,9)]
ccd=[f'https://www.classiccardeals.com/Inventory/location-Cadillac-Michigan/all-years/{mk}/all-models/all-series/all-bodystyles/all-types/page{p}/sort-DateDesc/AllInventory.aspx' for mk in ('Chevrolet','GMC') for p in range(1,5)]
with cf.ThreadPoolExecutor(6) as ex: pages=list(ex.map(get,bnb+ccd))
bl=set(); cl=set()
for s in pages[:len(bnb)]: bl|=set(re.findall(r'https://www.bnbautosales.com/inventory/used-[a-z0-9-]+',s))
for s in pages[len(bnb):]:
    cl|=set('https://www.classiccardeals.com'+x if x.startswith('/') else x for x in re.findall(r'(?:https://www.classiccardeals.com)?/Listing/\d+/[^"\'\s<>]+\.aspx',s))
print('bnb',len(bl),'ccd',len(cl))
oldb=set(open('../dec11/bnb_links.txt').read().split()); oldc=set(open('../dec11/ccd_links.txt').read().split())
for u in sorted(bl): 
    if u not in oldb or norm(u) not in K: print('BNB', 'KNOWN' if norm(u) in K else 'NEW  ', 'old' if u in oldb else 'new', u)
for u in sorted(cl):
    if u not in oldc: print('CCD','KNOWN' if norm(u) in K else 'NEW  ',u)
open('bnb_links.txt','w').write('\n'.join(sorted(bl))); open('ccd_links.txt','w').write('\n'.join(sorted(cl)))
