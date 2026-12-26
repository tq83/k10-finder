import re, json, glob, os
seen=[l.strip() for l in open('/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt') if l.strip()]
ids=set()
for l in seen:
    m=re.search(r'listings/view/(\d+)', l)
    if m: ids.add(m.group(1))
db=json.load(open('/workspace/k10-dashboard/listings.json'))
known={}
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    for k in ('url','previousUrl'):
      u=l.get(k) or ''
      m=re.search(r'listings/view/(\d+)', u)
      if m: known[m.group(1)]=(sec, l.get('id'), l.get('year'), l.get('price'), l.get('location'))

def cards(path):
    s=open(path).read()
    title=(re.search(r'<title[^>]*>(.*?)</title>', s, re.S) or [None,''])[1]
    links=[]
    for l in re.findall(r'/listings/view/\d+[^"\'\s]*', s):
        if l not in links: links.append(l)
    return title, links, s

for path in sorted(glob.glob('/workspace/k10-dashboard/dec26/cc_*.html')):
    title, links, s = cards(path)
    print('\n====', os.path.basename(path), '|', title, '| links', len(links))
    # pagination hints
    pages=sorted(set(re.findall(r'[?&]p=(\d+)', s)))
    print(' page params', pages[:15], 'results text', re.findall(r'([\d,]+)\s+(?:Results|Listings|Vehicles)', s)[:5])
    for l in links:
        i=re.search(r'view/(\d+)', l).group(1)
        st='SEEN' if i in ids else 'UNSEEN'
        print(f'  {st} {known.get(i)} {l}')
