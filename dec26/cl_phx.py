import re
s=open('/workspace/k10-dashboard/dec26/cl_phx_k10.html').read()
items=re.findall(r'<li class="cl-static-search-result" title="([^"]+)".*?<a href="([^"]+)".*?<div class="price">([^<]*)</div>', s, re.S)
print('items', len(items))
for t,h,p in items:
    loc=re.search(r'<div class="location">\s*([^<]*)', s[s.find(h):s.find(h)+800])
    print(p, '|', t, '|', h, '|', loc.group(1).strip() if loc else '')
# also dump li blocks titles
print('--- nearby query ---')
print('result-info', re.findall(r'cl-static-header[^>]*>.*?</div>', s, re.S)[:1])
