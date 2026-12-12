import re,html,json,sys,os,subprocess,concurrent.futures as cf
slugs=[s for s in open('all_slugs.txt').read().split() if re.match(r'[a-z0-9]+/(19[6-8]\d)-(chevrolet|gmc)-(c-k|sierra|r-v|k|v)',s)]
slugs=[s for s in slugs if 1966<=int(s.split('/')[1][:4])<=1987]
def get(s):
    id=s.split('/')[0]; f=f'pg_{id}.html'
    if not os.path.exists(f) or os.path.getsize(f)<10000:
        subprocess.run(['curl','-sL','-A','Mozilla/5.0','-o',f,'https://www.classiccardeals.com/vehicles/'+s])
    t=open(f,errors='ignore').read()
    s2=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    x=html.unescape(re.sub(r'<[^>]+>','\n',s2)); x=re.sub(r'\n\s*\n+','\n',x)
    def after(lbl):
        if lbl=='Location':
            m=re.search(r'\nLocation\n([^\n]+, US)',x); return m.group(1) if m else None
        m=re.search(r'\nSpecs\n.*?\n'+lbl+r'\n([^\n]+)',x,re.S); return m.group(1).strip() if m else None
    pm=re.search(r'\n(\$[\d,]+)\n',x)
    hl=re.search(r'\nHighlights\n(.*?)\nDescription\n',x,re.S)
    d=re.search(r'\nDescription\n(.*?)\nImportant Information',x,re.S)
    vin=re.search(r'\b([0-9A-Z]{2}[A-Z0-9]{8,15})\b', d.group(1) if d else '')
    img=re.search(r'"image":"([^"]+)"',t)
    return dict(slug=s,price=pm.group(1) if pm else None,loc=after('Location'),mi=after('Mileage'),drv=after('Drivetrain'),eng=after('Engine'),trans=after('Transmission'),
        hl=(hl.group(1).replace('\n',' | ')[:200] if hl else ''),desc=(d.group(1).strip()[:600] if d else ''),img=img.group(1) if img else None)
with cf.ThreadPoolExecutor(6) as ex: R=list(ex.map(get,slugs))
json.dump(R,open('trucks.json','w'),indent=1)
for r in R: print(r['slug'],r['price'],r['mi'],r['loc'],r['drv'],'||',r['hl'][:120])
