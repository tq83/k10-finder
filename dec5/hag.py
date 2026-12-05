import re,subprocess,sys,concurrent.futures as cf
def go(u):
    s=subprocess.run(['curl','-sL','--max-time','30',u],capture_output=True,text=True,errors='ignore').stdout
    m=re.search(r'"endDateTime":"([^"]+)".{0,300}?"status":"([A-Z_]+)".{0,200}?"hasBeenSold":(true|false)',s)
    return u, (m.groups() if m else ('?','?','?'))
with cf.ThreadPoolExecutor(8) as ex:
    for u,r in ex.map(go,sys.argv[1:]): print(r,u)
