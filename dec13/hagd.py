import re,sys,json,subprocess,html
for u in sys.argv[1:]:
    s=subprocess.run(['curl','-sL','--max-time','30',u],capture_output=True,text=True,errors='ignore').stdout
    print('=====',u, len(s))
    def g(k,n=200):
        m=re.search(r'"'+k+r'":("(?:[^"\\]|\\.)*"|[\d.]+|true|false|null)',s); return m.group(1)[:n] if m else None
    for k in ['title','vin','status','endDateTime','currentBid','bidCount','reserveStatus','hasReserve','price','askingPrice','mileage','odometer','city','state','zipCode','transmission','engine','driveType','drivetrain','exteriorColor','hasBeenSold','soldPrice']:
        v=g(k)
        if v not in (None,'null'): print(' ',k,v)
    m=re.search(r'"description":"((?:[^"\\]|\\.)*)"',s)
    if m: print('  DESC',re.sub(r'<[^>]+>',' ',json.loads('"'+m.group(1)+'"'))[:1800])
