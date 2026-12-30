from common import *
cl=load("cl_results.json")
prev={norm(x["url"]) for x in json.load(open("/workspace/k10-dashboard/dec29/cl_results.json"))["items"]}
for x in cl["items"]:
 if x["seen"] or x["known"]:continue
 t=html.unescape(x["title"])
 d=re.sub(r"[^0-9]","",x["price"] or "")
 p=int(d) if d else 0
 if p and not (17000<=p<=55000):continue
 yr=re.search(r"\b(19\d\d|20\d\d)\b",t+" "+x["url"])
 y=int(yr.group(1)) if yr else None
 fresh=norm(x["url"]) not in prev
 if y and not 1967<=y<=1987:continue
 if re.search(r"ford|dodge|ram\b|toyota|jeep|nissan|datsun|blazer|suburban|camaro|corvette|s10|s-10|malibu|impala|chevelle|caprice|el.camino|honda|bmw|tesla|tahoe|colorado|vandura|express|boulder|stakebed|savana|serrano|canyon|yukon|lancia",t,re.I) and not re.search(r"k-?10|k-?15\b|k1500",t,re.I):continue
 if y or fresh or re.search(r"k-?10|k-?15|square|classic|vintage|old",t,re.I):
  print("FRESH" if fresh else "old",x["subs"][0],x["price"],"|",t[:100],"|",x["url"].replace("https://www.craigslist.org/view/d/",""),"|",",".join(x["qs"]))
