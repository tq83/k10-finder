import re
s=open('/workspace/k10-dashboard/dec26/cc_try1.html').read()
# find sort controls
for m in re.finditer(r'(?i)sort', s):
    frag=s[max(0,m.start()-80):m.start()+160].replace('\n',' ')
    if 'sortable' in frag.lower():
        continue
    print(frag[:240])
    print('---')
