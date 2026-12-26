import re, json
s=open('/workspace/k10-dashboard/dec26/hag_k10.html').read()
m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', s, re.S)
data=json.loads(m.group(1))
print(data.keys())
pp=data.get('props',{}).get('pageProps',{})
print('pageProps keys', list(pp.keys())[:40])
# print structure sizes
def summarize(o, depth=0, path='root'):
    if depth>3: return
    if isinstance(o, dict):
        print('  '*depth + path + ' dict ' + ','.join(list(o.keys())[:25]))
        for k,v in list(o.items())[:20]:
            if isinstance(v, (dict, list)):
                summarize(v, depth+1, k)
    elif isinstance(o, list):
        print('  '*depth + path + f' list {len(o)}')
        if o and isinstance(o[0], (dict, list)):
            summarize(o[0], depth+1, path+'[0]')
summarize(pp)
