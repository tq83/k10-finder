from common import *
SKIP = ("facebook.com","ebay.com","hemmings.com","classic.com","carsandbids.com","mecum.com")
os.makedirs(D+"/pages",exist_ok=True)
todo=[]
for l in db["listings"]:
 h=(urlparse(l.get("url","")).hostname or "").lower().removeprefix("www.")
 if any(h==d or h.endswith("."+d) for d in SKIP): continue
 todo.append(l)

def check(l):
 u=l["url"]
 st,final,body=fetch(u)
 if st in (0,202,403,429):
   # public curl fallback is plain default client
   st2,final2,body2=curl(u)
   if st2 and st2 not in (202,403,429): st,final,body=st2,final2,body2
 if st in (202,403,429,0):
   pass
 open(f"{D}/pages/{l['id']}.html","w").write(body)
 title=""
 m=re.search(r"<title[^>]*>(.*?)</title>",body,re.S|re.I)
 if m: title=re.sub(r"\s+"," ",html.unescape(m.group(1))).strip()
 prices=re.findall(r'"price"\s*:\s*"?([\d.]+)',body)
 avail=re.findall(r'"availability"\s*:\s*"([^"]+)"',body)
 t=text(body) if body else ""
 flags=list(dict.fromkeys(m.group(0) for m in re.finditer(r".{0,70}(?:\bsold\b|no longer available|has been deleted|posting has expired|auction has ended|listing has ended|pending sale|sale pending).{0,70}",t,re.I)))[:6]
 return dict(id=l["id"],url=u,host=(urlparse(u).hostname or ""),status=st,finalUrl=final,title=title,oldPrice=l.get("price"),prices=list(dict.fromkeys(prices))[:8],avail=list(dict.fromkeys(avail))[:4],len=len(body),flags=flags)

print("Checking",len(todo),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
 res=list(ex.map(check,todo))
save("upkeep_raw.json",res)
print(Counter((r["host"].removeprefix("www."),r["status"]) for r in res))
