import re, json, datetime
SEENF="/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt"
def norm(u): return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())
seen=set(norm(l) for l in open(SEENF) if l.strip())
db=json.load(open('/workspace/k10-dashboard/listings.json'))
known=set()
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    if l.get('url'): known.add(norm(l['url']))
    for k in ('previousUrl','relistOf'):
      if l.get(k): known.add(norm(l[k]))
tz=datetime.timezone(datetime.timedelta(hours=-7))
s=open('bat_auctions.html').read()
idx=s.index("auctionsCurrentInitialData = ")+len("auctionsCurrentInitialData = ")
d,_=json.JSONDecoder().raw_decode(s[idx:])
items=d["items"]
print("live",len(items))
for it in items:
  t=it["title"]
  if re.search(r'(?i)(chevrolet|gmc|chevy)', t) and re.search(r'(?i)(truck|pickup|\bk-?1[05]\b|\bk-?20\b|k1500|k2500|v10|v15|4x4|4×4|sierra|silverado|scottsdale|cheyenne|square)', t):
    ym=re.search(r'(19\d\d)', t); 
    if not ym: continue
    y=int(ym.group(1))
    if y<1967 or y>1987: continue
    u=norm(it['url'])
    st='SEEN' if u in seen else ('KNOWN' if u in known else 'NEW')
    end=datetime.datetime.fromtimestamp(it["timestamp_end"], tz).strftime("%Y-%m-%dT%H:%M")
    print(f"  [{st}] ${it.get('current_bid')} | {t} | ends {end} | {it['url']}")
for f in ['bat_ck_73_91','bat_ck_67_72','bat_gmc_73_91','bat_gmc_67_72']:
  s=open(f+'.html').read()
  # find json data
  m=re.search(r'var (\w+InitialData) = ', s)
  print(f, m.group(1) if m else None)
