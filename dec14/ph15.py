import re,sys
sys.path.insert(0,'dec14')
from knownlib import norm,K
t=open('browser_dedupe_dec14.txt').read()
urls=[]
for u in re.findall(r'https?://(?:www\.)?(?:facebook\.com/marketplace/item/\d+|ebay\.com/itm/\d+|mecum\.com/lots/\d+/[^/\s]+|carsandbids\.com/auctions/[^\s]+|hemmings\.com/[^\s)]+)',t):
    if u not in urls: urls.append(u)
for p in re.findall(r'(/(?:classifieds/)?listing/[a-z0-9-]+-\d{6,7})',t):
    u='https://www.hemmings.com'+p
    if u not in urls: urls.append(u)
for u in urls:
    n=norm(u if u.startswith('http') else 'https://'+u)
    # match on id too
    idm=re.search(r'(\d{6,})',n)
    hit = n in K or (idm and any(idm.group(1) in k for k in K))
    print('KNOWN' if hit else 'NEW  ',u)
