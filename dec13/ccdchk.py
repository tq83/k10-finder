import re,html,subprocess,concurrent.futures as cf
rows=[l.split() for l in open('ccd_tracked.txt')]
def go(r):
    id_,p,u=r
    out=subprocess.run(['curl','-sL','--max-time','40','-w','\n__E__%{http_code} %{url_effective}',u],capture_output=True,text=True,errors='ignore').stdout
    s,meta=out.rsplit('__E__',1)
    ti=re.search(r'<title>([^<]*)',s)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
    pr=re.findall(r'\$[\d,]{5,}',(ti.group(1) if ti else '')) or re.findall(r'(?i)price[^$]{0,20}(\$[\d,]{5,})',t)[:2]
    fl=set(x.lower() for x in re.findall(r'(?i)\b(sold|sale pending|no longer available)\b',t[:5000]))
    return f"{id_} tracked={p} | {meta.strip()[:3]} | {html.unescape(ti.group(1)).strip()[:110] if ti else ''} | {pr} | {fl}"
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(go,rows): print(r)
