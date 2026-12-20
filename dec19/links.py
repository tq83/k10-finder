import re,json,sys,html
def norm(u): return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())
seen=set(norm(l) for l in open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") if l.strip())
db=json.load(open('/workspace/k10-dashboard/listings.json'))
known={}
for sec in ('listings','removed','comps'):
  for l in db[sec]:
    if l.get('url'): known[norm(l['url'])]=sec+':'+str(l.get('id'))
KW=re.compile(r'(?i)(k-?10|k-?15|k-?1500|k-?20|v-?10|v-?1500|4x4|4-x-4|square)')
for spec in sys.argv[1:]:
  f,base,pat=spec.split('|')
  try: s=open(f,errors='ignore').read()
  except Exception as e: print(f,e); continue
  links=[]
  for l in re.findall(pat, s):
    if l.startswith('/'): l=base+l
    if l not in links: links.append(l)
  print(f"\n===== {f}: {len(links)} links")
  for l in links:
    n=norm(l)
    if KW.search(l) or re.search(r'(?i)(19[67]\d|198[0-7]).*(chevrolet|gmc|chevy)', l):
      tag='SEEN' if n in seen else ('KNOWN '+known[n] if n in known else 'NEW')
      print(f"  [{tag}] {l}")
