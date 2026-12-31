from common import *
from datetime import datetime, timezone, timedelta
xs=load("bat_all.json")
print(Counter((x["_file"],x["_var"],str(x.get("active"))) for x in xs))
s=open(D+"/src/bat_auctions.html").read()
m=re.search(r"var auctionsCurrentInitialData\s*=\s*",s)
o,_=json.JSONDecoder().raw_decode(s[m.end():])
print({k:v for k,v in o.items() if k!="items"},len(o["items"]))
az=timezone(timedelta(hours=-7))
for x in xs:
 t=html.unescape(x.get("title",""))
 blob=t+" "+x["url"]
 if x.get("active") and re.search(r"chevrolet|chevy|gmc",blob,re.I) and re.search(r"19(6[7-9]|7\d|8[0-7])",blob):
  end=datetime.fromtimestamp(x["timestamp_end"],az).isoformat() if x.get("timestamp_end") else None
  print("SEEN" if norm(x["url"]) in seen else "NEW",t,"|",x.get("current_bid"),x.get("current_bid_label"),"|",end,"|",x.get("country"),"|",x["url"])
 print() if False else None
