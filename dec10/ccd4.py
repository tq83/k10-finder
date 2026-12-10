import re,html,sys,subprocess,concurrent.futures as cf
def go(u):
    s=subprocess.run(['curl','-sL','--max-time','40',u],capture_output=True,text=True,errors='ignore').stdout
    ti=re.search(r'<title>([^<]*)',s)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
    i=t.find('Vehicle Description'); d=t[i:i+3000] if i>=0 else t[:3000]
    hits=[d[max(0,m.start()-60):m.end()+60] for m in re.finditer(r'(?i)4x4|4wd|four[- ]wheel|transfer case|k10|k-10|k15|k20|np205|np208|np203|lockout|hubs',d)][:4]
    return f"{u}\n  {html.unescape(ti.group(1)).strip()[:90] if ti else ''} | {hits}"
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(go,sys.argv[1:]): print(r)
