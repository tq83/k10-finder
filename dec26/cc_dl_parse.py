import re, json, os
seen=[l.strip() for l in open('/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt') if l.strip()]
ids=set()
for l in seen:
    m=re.search(r'listings/view/(\d+)', l)
    if m: ids.add(m.group(1))
db=json.load(open('/workspace/k10-dashboard/listings.json'))
known={}
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    blob=json.dumps(l)
    for m in re.finditer(r'listings/view/(\d+)', blob):
        known.setdefault(m.group(1), []).append((sec, l.get('id'), l.get('year'), l.get('price'), l.get('location')))

for path in ['cc_dl_k10.html','cc_dl_6772.html','cc_6772p2.html','cc_dl_gmc.html','cc_dl_gmc6772.html','cc_dl_sierra.html','cc_dl_k20.html']:
    s=open('/workspace/k10-dashboard/dec26/'+path).read()
    title=(re.search(r'<title[^>]*>(.*?)</title>', s, re.S) or [None,''])[1]
    links=[]
    for l in re.findall(r'/listings/view/\d+[^"\'\s]*', s):
        if l not in links: links.append(l)
    print('\n====', path, '|', title, '|', len(links), '| pages', sorted(set(re.findall(r'[?&]p=(\d+)', s))))
    for l in links:
        i=re.search(r'view/(\d+)', l).group(1)
        st='SEEN' if i in ids else 'UNSEEN'
        print(f'  {st} {i} {known.get(i)} {l}')
