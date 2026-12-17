import json,re,subprocess,concurrent.futures as cf
d=json.load(open('../listings.json'))
L=[l for l in d['listings'] if l.get('priceType')!='bid' and 'facebook' not in l['url']]
def go(l):
    r=subprocess.run(['curl','-sL','--max-time','25','-w','\n__E__%{http_code}',l['url']],capture_output=True,text=True,errors='ignore').stdout
    s,code=r.rsplit('__E__',1); code=code.strip()
    p=l.get('price'); has=None
    if p: has=(f"{p:,}" in s) or (f'"price":{p}' in s) or (f'{p}' in s)
    flags=sorted(set(x.lower() for x in re.findall(r'(?i)\b(sold|sale pending|pending|no longer available|this listing has ended|has been removed|item is no longer)\b',re.sub(r'<script.*?</script>','',s,flags=re.S))))
    return l['id'],code,len(s),p,has,flags,l['url']
with cf.ThreadPoolExecutor(10) as ex:
    res=list(ex.map(go,L))
for r in sorted(res,key=lambda x:(x[1],x[4] is True)): print(*r)
