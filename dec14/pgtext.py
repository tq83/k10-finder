import sys,re,html,subprocess
for u in sys.argv[1:]:
    s=subprocess.run(['curl','-sL','--max-time','30',u],capture_output=True,text=True,errors='ignore').stdout
    ti=re.search(r'<title>([^<]*)',s)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
    print('===',u); print('TITLE:',html.unescape(ti.group(1)).strip() if ti else '')
    print('PRICES:',re.findall(r'\$[\d,]{5,}',t)[:4])
    m=re.search(r'(?i)(4x4|4wd|4×4|four-wheel|2wd|rwd)',t); print('DRIVE:',t[max(0,m.start()-250):m.start()+150] if m else 'none')
