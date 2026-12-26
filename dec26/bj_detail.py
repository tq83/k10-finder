import re, html
for f in ['bj_k20_new.html','bj_1500_new.html']:
    s=open('/workspace/k10-dashboard/dec26/'+f, errors='ignore').read()
    t=re.sub(r'<[^>]+>', ' ', s)
    t=html.unescape(t)
    t=re.sub(r'\s+', ' ', t)
    print('====', f, len(s))
    i=t.find('Vehicle Details')
    print(t[i:i+2200] if i>=0 else 'no details')
    print()
