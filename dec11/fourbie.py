import re,subprocess,concurrent.futures as cf,sys
sys.path.insert(0,'.')
from knownlib import norm,K
def go(p):
    s=subprocess.run(['curl','-sL','--max-time','30',f'https://www.fourbieexchange.com/listings?page={p}'],capture_output=True,text=True,errors='ignore').stdout
    return set(re.findall(r'https://www.fourbieexchange.com/listing/[^"\'\s<>]+',s))
allp=set()
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(go,range(1,61)): allp|=r
for u in re.findall(r'https://www.fourbieexchange.com/listing/[^"\'\s<>]+',open('fb_sq.html').read()): allp.add(u)
open('fourbie_links.txt','w').write('\n'.join(sorted(allp)))
print(len(allp))
old=set(open('../dec10/fourbie_links.txt').read().split())
for u in sorted(allp-old):
    print('KNOWN' if norm(u) in K else 'NEW  ',u)
