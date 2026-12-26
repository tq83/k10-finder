import re
s=open('/workspace/k10-dashboard/dec26/cl_houston.html', errors='ignore').read()
for pat in ['datetime="[^"]+"', 'posted:', 'updated:', 'post id:']:
    print(pat, re.findall(pat, s)[:8])
print('title', re.findall(r'<title>(.*?)</title>', s)[:1])
# attr groups
for m in re.finditer(r'attr[^>]*>', s):
    pass
attrs=re.findall(r'<span class="labl">([^<]+)</span>\s*<span class="valu">([^<]+)', s)
print('attrs', attrs)
print('price', re.findall(r'class="price">([^<]+)', s)[:3])
