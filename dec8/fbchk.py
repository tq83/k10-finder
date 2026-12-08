import re,html,sys,subprocess,concurrent.futures as cf
def go(u):
    s=subprocess.run(['curl','-sL','--max-time','30',u],capture_output=True,text=True,errors='ignore').stdout
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
    i=t.find('Back to Listings'); seg=t[i:i+700]
    seg=seg.split('Similar trucks')[0]
    sold='SOLD' if re.search(r'\bSold\b|\bSOLD\b',t[i:i+400]) else ''
    return f"{u}\n   {sold} {seg[:650]}"
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(go,sys.argv[1:]): print(r)
