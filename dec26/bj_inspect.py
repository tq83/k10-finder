import re
s=open('/workspace/k10-dashboard/dec26/bjsc.html').read()
print('len', len(s))
for term in ['K10','k10','Pickup','pickup','Chevrolet','lot_number','lotNumber','slug','vehicle']:
    print(term, s.count(term))
texts=re.findall(r'>([^<>]{3,100})<', s)
interesting=[t.strip() for t in texts if re.search(r'(?i)chevrolet|gmc|k10|pickup|lot |docket', t)]
print('interesting', len(interesting))
for t in interesting[:100]:
    print(' ', t)
print('--- chevrolet contexts ---')
n=0
for m in re.finditer('Chevrolet', s):
    frag=s[max(0,m.start()-60):m.start()+140].replace('\n',' ')
    if 'Brandmark' in frag or 'logo' in frag.lower() or '.jpg' in frag or '.png' in frag:
        continue
    print(frag[:220])
    print('---')
    n+=1
    if n>40: break
