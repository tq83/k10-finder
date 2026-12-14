import re,json,datetime,sys
sys.path.insert(0,'.')
from knownlib import norm,K
s=open('bat_auctions.html').read()
i=s.index('auctionsCurrentInitialData = ')+len('auctionsCurrentInitialData = ')
d,_=json.JSONDecoder().raw_decode(s[i:])
items=d['items']; print(len(items))
tz=datetime.timezone(datetime.timedelta(hours=-7))
for it in items:
    t=it['title']
    if re.search(r'(?i)(chevrolet|gmc|chevy)',t) and re.search(r'(?i)k10|k20|k5|k15|k1500|k2500|k25|v10|v15|c10|c/k|pickup|sierra|silverado|scottsdale|cheyenne|jimmy|blazer|squarebody|4x4',t):
        ym=re.search(r'(19\d\d)',t)
        if not ym: continue
        y=int(ym.group(1))
        if y<1967 or y>1987: continue
        st='KNOWN' if norm(it['url']) in K else 'NEW'
        end=datetime.datetime.fromtimestamp(it['timestamp_end'],tz).strftime('%a %b %d %I:%M %p')
        print(st,t,'|',it.get('current_bid'),'|',end,'|',it['url'])
