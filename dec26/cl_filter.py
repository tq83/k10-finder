import json, re
d=json.load(open('/workspace/k10-dashboard/dec26/cl_results2.json'))
print('errors', d['errors'], 'unique', len(d['items']))
def pn(p):
    x=re.sub(r'[^0-9]','', p or '')
    return int(x) if x else None
rows=[]
for x in d['items']:
    t=x['title']
    yr=re.search(r'\b(19[6-8]\d)\b', t)
    y=int(yr.group(1)) if yr else None
    blob=(t+' '+x['url']).lower()
    key=bool(re.search(r'k-?10|k10|v-?10|v10|k-?15\b|k1500|k-1500|square ?body|squarebody|c/k|ck10|k-?20', blob))
    year_ok = y is None or (1967 <= y <= 1987)
    if not key:
        continue
    if y and (y < 1967 or y > 1987):
        continue
    flag='SEEN' if x['seen'] else ('KNOWN' if x['known'] else 'NEW')
    rows.append((flag, y, pn(x['price']), x))
print('relevant', len(rows))
for flag,y,p,x in sorted(rows, key=lambda z: (z[0], z[1] or 0)):
    print(f"[{flag}] y={y} {x['price']} | {x['title'][:110]} | {x['loc']} | {','.join(x['subs'])} | {x['url']}")
