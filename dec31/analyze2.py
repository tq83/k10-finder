from parse_dealers import *
import glob
P="/workspace/k10-dashboard/dec30"
print("=== GW diff")
a=set(load("gateway_rows.json")); b=set(json.load(open(P+"/gateway_rows.json")))
print("added",[u for u in a-b]);print("removed",[u for u in b-a])
print(open(D+"/src/gw_sm_nat.xml").read()[:100])

print("=== BaT new recently completed / changed")
xs=load("bat_all.json")
old={x["url"]:x for x in json.load(open(P+"/bat_all.json"))}
for x in xs:
 t=html.unescape(x.get("title",""))
 blob=t+" "+x["url"]
 if x["url"] not in old and re.search(r"chevrolet|chevy|gmc",blob,re.I):
   print("fresh",x.get("active"),t,x.get("current_bid"),x.get("sold_text"),x["url"])
 for_end=None
s=open(D+"/src/bat_auctions.html").read()
print("bat pagination",list(dict.fromkeys(re.findall(r'.{0,60}(?:auctionsCurrent|total_pages|per_page|total_items|load.more).{0,100}',s,re.I)))[:0])
print([ (k, len(str(v))) for k,v in xs[0].items()])

print("=== BJ")
bj=json.load(open(P+"/bj_index.json"))
print(Counter(x.get("year") for x in bj).most_common(5))
print(Counter(x.get("make") for x in bj).most_common(8))

print("=== upkeep")
