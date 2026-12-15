import re,html,sys,subprocess,concurrent.futures as cf
def go(u):
    r=subprocess.run(['curl','-sL','--max-time','30','-w','\n__E__%{http_code} %{url_effective}',u],capture_output=True,text=True,errors='ignore').stdout
    s,meta=r.rsplit('__E__',1)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
    ti=re.search(r'<title>([^<]*)',s)
    pr=re.findall(r'\$\s?[\d,]{5,}',t)[:6]
    flags=set(x.lower() for x in re.findall(r'(?i)\b(sold|pending|no longer available|ended|not for retail sale|sale pending)\b',t))
    return f"{meta.strip()} | {ti.group(1).strip()[:90] if ti else ''} | {pr} | {flags}"
us=sys.argv[1:]
with cf.ThreadPoolExecutor(8) as ex:
    for u,r in zip(us,ex.map(go,us)): print(r)
