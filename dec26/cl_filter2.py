import json, re
d=json.load(open('/workspace/k10-dashboard/dec26/cl_results2.json'))
def year_of(t, url):
    for src in (t, url):
        m=re.search(r'\b(19[5-9]\d|20[0-2]\d)\b', src)
        if m: return int(m.group(1))
    return None
rows=[]
for x in d['items']:
    t=x['title']
    y=year_of(t, x['url'])
    blob=(t+' '+x['url']).lower()
    if y is None or not (1967 <= y <= 1987):
        continue
    if not re.search(r'chevrolet|chevy|gmc', blob):
        continue
    flag='SEEN' if x['seen'] else ('KNOWN' if x['known'] else 'NEW')
    rows.append((flag, y, x))
print('chevy/gmc 1967-1987', len(rows))
for flag,y,x in sorted(rows, key=lambda z: (z[0]!='NEW', z[1], z[2]['title'])):
    print(f"[{flag}] {y} {x['price']} | {x['title'][:120]} | {x['loc']} | {','.join(x['subs'])} | {x['url']}")
