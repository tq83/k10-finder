import re,sys,json,subprocess
for u in sys.argv[1:]:
    s=subprocess.run(['curl','-sL','--max-time','30',u],capture_output=True,text=True,errors='ignore').stdout
    m=re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>',s,re.S)
    if not m: print('NO NEXT',u); continue
    d=json.loads(m.group(1))
    # find listing object: dict containing 'vin' and 'endDateTime' or 'price', with id in url
    lid=u.rstrip('/').split('/')[-1]
    found=[]
    def walk(o):
        if isinstance(o,dict):
            if o.get('id')==lid or o.get('listingId')==lid or o.get('slug')==lid: found.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    walk(d)
    print('=====',u,len(found))
    for o in found[:2]:
        keys={k:o[k] for k in o if not isinstance(o[k],(dict,list)) and k not in('description',)}
        print(json.dumps(keys)[:1500])
        for k in ('auction','classified','vehicle','location','pricing'):
            if isinstance(o.get(k),dict): print(' ',k,json.dumps({kk:vv for kk,vv in o[k].items() if not isinstance(vv,(dict,list))})[:800])
