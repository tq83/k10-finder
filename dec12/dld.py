import subprocess,concurrent.futures as cf,re
us=[l.strip() for l in open('dealers.txt') if l.strip()]
def go(u):
    f='d_'+re.sub(r'[^a-z0-9]+','_',u.split('//')[1].removeprefix('www.'))[:40]+'.html'
    r=subprocess.run(['curl','-sL','--max-time','40','-o',f,'-w','%{http_code}',u],capture_output=True,text=True)
    import os; return u,r.stdout,os.path.getsize(f) if os.path.exists(f) else 0
with cf.ThreadPoolExecutor(8) as ex:
    for x in ex.map(go,us): print(*x)
