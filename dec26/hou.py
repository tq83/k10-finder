import json, re, subprocess
subprocess.check_call(['git','-C','/workspace/k10-dashboard','show','e6630f2:listings.json'], stdout=open('/tmp/nov22.json','w'))
d=json.load(open('/tmp/nov22.json'))
for sec in d:
  if not isinstance(d[sec], list):
    continue
  for l in d[sec]:
    blob=json.dumps(l)
    if l.get('id')=='k10-261' or 'houston-1985' in blob or '1GCEK14H0FS182284' in blob:
      print('SEC', sec)
      print(json.dumps(l, indent=2)[:4500])
s=open('/workspace/k10-dashboard/dec26/cl_houston.html', errors='ignore').read()
imgs=re.findall(r'https://images\.craigslist\.org/[^"\'\s>]+', s)
uniq=[]
for u in imgs:
    u=u.replace('&amp;','&')
    if u not in uniq:
        uniq.append(u)
print('IMGCOUNT', len(uniq))
for u in uniq:
    print(u)
print('deleted', 'this posting has been deleted' in s.lower())
print('pending', 'pending' in s.lower())
