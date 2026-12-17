import json,sys
d=json.load(open('../listings.json'))
allv=[(s,l) for s in ('listings','removed','comps') for l in d[s]]
for tok in sys.argv[1:]:
    y,p=map(int,tok.split(':'))
    hits=[(s,l.get('id'),l.get('price'),l.get('url')) for s,l in allv if l.get('year')==y and l.get('price') and abs(l['price']-p)<=300]
    alt=[(s,l.get('id'),l.get('price'),l.get('url')) for s,l in allv if l.get('year')==y and str(p) in (l.get('notes') or '').replace(',','')]
    print(tok, hits or ('NOTES:',alt[:3]) if (hits or alt) else 'NO MATCH')
