import json,sys,re
d=json.load(open('/workspace/k10-dashboard/listings.json'))
pat=re.compile(sys.argv[1],re.I)
for sec in ('listings','removed','comps'):
    for l in d[sec]:
        s=json.dumps(l)
        if pat.search(s):
            print(sec,l.get('id'),l.get('year'),l.get('make'),l.get('model'),'|',l.get('price',l.get('soldPrice')),l.get('mileage'),l.get('location'),'|',l.get('source'),'|',l.get('url'))
