from common import *
from bs4 import BeautifulSoup
by={l["id"]:l for l in db["listings"]}

fs=open(D+"/cands/fb_87gmc.html").read()
fb=list(dict.fromkeys(re.findall(r'https://www\.fourbieexchange\.com/storage/uploads/9470/[^\s"<>\\]+?\.jpg',fs.replace("\\/","/"))))[:15]

ds=open(D+"/cands/davis_87v10.html").read()
davis=list(dict.fromkeys(re.findall(r'https://www\.jtzimages\.com/dealers/davisas/1GCEV14K7HJ142893[A-Z]+\.jpg',ds)))[:15]

a=[x for x in load("bj_relevant.json") if str(x["item_id"])=="307090"][0]
bj=list(dict.fromkeys([a["main_image_url"]]+[x["image_url"] for x in a["images"] if x.get("image_url")]))[:15]

w=open(D+"/cands/ww_11718.html").read().replace("\\/","/").replace("&amp;","&")
wi=list(dict.fromkeys(re.findall(r'https://cdn\.dealeraccelerate\.com/worldwide/[^\s"<>\\]+',w)))
# group by image directory preceding resolution
groups={}
for u in wi:
 u=html.unescape(u).split(",")[0]
 m=re.match(r'(https://cdn\.dealeraccelerate\.com/worldwide/[^/]+/[^/]+)/[^/]+/(\d+x\d+)/(.*)',u)
 if m:groups.setdefault(m.group(1),[]).append(u)
ww=[]
for g,us in groups.items():
 large=[u for u in us if "/1920x1440/" in u]
 ww.append((large or us)[0])
ww=ww[:15]

loc=list(dict.fromkeys(m.group(0) for m in re.finditer(r'.{0,80}(?:Denver|Colorado|, CO\b).{0,80}',text(w))))[:5]
print("WW locations",loc,"images",len(ww),ww[:2])

listings=[
dict(year=1987,make="GMC",model="V1500",trim="4x4, lifted, red over red (Fourbie Exchange)",
 engine="5.7L V8, fuel injected",transmission="700R4 automatic, 4x4",
 price=37900,priceType="ask",auctionEnd=None,mileage=81859,mileageNote="81,859 miles listed",
 location="Grand Rapids, MI",state="MI",lat=42.9634,lng=-85.6681,source="Fourbie Exchange",
 url="https://www.fourbieexchange.com/listing/1987-gmc-rv-1500-series-v1500",imageUrls=fb,
 condition=["clean title","lift","off-road tires","red over red","dealer"],
 redFlags="Additional dealer fees may apply. The generic description doesn't mention rust, mechanical history, or whether the engine is original. A previously reported Hemmings ad for a 1987 GMC 1500 in Grand Rapids ($30,180, Dec 14) could be the same truck, but that is unconfirmed.",
 notes="Garage Kept Motors, seller stock #26351. VIN 1GTEV14K0HF717239. Red exterior and red interior, lift, off-road tires; clean title.",
 valueRating="fair",valueReason="Fair but toward the upper end: auction comps for driver square-body 4x4s were about $30,800-$32,500, while a repainted 1987 V10 brought $46,000 on BaT."),
dict(year=1987,make="Chevrolet",model="V10",trim="V-10 short bed 4x4, white, stock height",
 engine="5.7L TBI fuel-injected V8",transmission="4-speed manual, 4x4",
 price=44995,priceType="ask",auctionEnd=None,mileage=17605,mileageNote="17,605 miles listed; not described as actual or original",
 location="North Chesterfield, VA",state="VA",lat=37.4499,lng=-77.4680,source="Davis Auto Sales",
 url="https://www.davisautosales.com/windowsticker/vehicle/1275298/1987_CHEVROLET_V-10",imageUrls=davis,
 condition=["stock height","repaint","updated interior","4-speed manual","A/C"],
 redFlags="Title status and rust are not stated. Low mileage is shown but not verified as original. Same $44,995 price on davis4x4.com.",
 notes="Davis Auto Sales stock #87C2893. VIN 1GCEV14K7HJ142893. White over brown; recent paint, trim and interior work, fresh service and inspection, 31-inch mud tires on factory Rally wheels, A/C.",
 valueRating="pricey",valueReason="A bit pricey: $44,995 is close to the $46,000 BaT sale of a 1987 V10, and well above $30,800-$37,500 for several restored or upgraded square-body 4x4s."),
dict(year=1982,make="Chevrolet",model="K10",trim="Custom short bed 4x4, Porsche Aventurine Green (Barrett-Jackson Scottsdale 2027)",
 engine="350ci V8",transmission="SM465 4-speed manual / NP208 transfer case",
 price=None,priceType="bid",auctionEnd=None,mileage=None,mileageNote="Not listed by Barrett-Jackson",
 location="Scottsdale, AZ",state="AZ",lat=33.6352,lng=-111.9082,source="Barrett-Jackson (Scottsdale 2027, No Reserve)",
 url="https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/1982-chevrolet-k10-custom-pickup-307090",imageUrls=bj,
 condition=["frame-off restoration","6-inch lift","four-wheel disc brakes","custom interior","No Reserve"],
 redFlags="No Reserve auction lot; no bid or estimate posted, so it could sell above $50,000. Mileage and title details not listed. Heavily customized.",
 notes="New Barrett-Jackson lot ID 307090, status Available. VIN 2GCEK14D8C1138591. Factory short-bed K10 4x4 chassis; frame-off rotisserie restoration, 6-inch Rough Country lift, 35-inch tires, houndstooth interior. Scottsdale auction Jan 23-31, 2027; specific run time not listed.",
 valueRating="fair",valueReason="No current price; a reasonable ceiling would be about $40,000-$50,000, above the $32,000 Mecum result for a frame-off 1978 K10 and near the $45,750 BaT result for a lifted 1970 K10."),
]

wsoup=BeautifulSoup(w,"html.parser")
wt=text(w)
old=by["k10-351"]
replacement=dict(year=1972,make="GMC",model="K1500",trim="Long-bed fleetside 4x4, black, 4-speed (Worldwide Vintage Autos)",
 engine="V8 (size not stated)",transmission="4-speed manual, 4x4",
 price=39900,priceType="ask",auctionEnd=None,mileage=None,
 mileageNote="Mileage exempt; current page does not show an odometer reading (previous listing showed 34,596)",
 location="Denver, CO",state="CO",lat=old["lat"],lng=old["lng"],
 source="Worldwide Vintage Autos (consignment dealer, stock CTP5816)",
 url="https://www.worldwidevintageautos.com/vehicles/11718/1972-gmc-k1500",imageUrls=ww,
 condition=["consignment dealer","4-speed manual","front disc brakes","aftermarket wheels","mileage exempt"],
 redFlags="Relist of k10-351 at the same $39,900. Thin description; engine size, title status and rust aren't stated.",
 notes="RELIST, same price: k10-351 ($39,900) now shows Vehicle Not Found at /vehicles/22695/1972-gmc-k1500. Same VIN TKE142B503878 and stock CTP5816. Open Country tires, Fuel wheels, front disc brakes, dual exhaust.",
 valueRating="pricey",valueReason="Pricey: comparable 1972 K-series 4x4s sold for about $25,000-$31,900 at recent auctions.")
listings.append(replacement)
for l in listings:
 l["imageUrl"]=l["imageUrls"][0] if l["imageUrls"] else None

updates=[]
for i,p in [("k10-137",23950),("k10-31",35110),("k10-60",29900),("k10-229",37997)]:
 updates.append(dict(url=by[i]["url"],price=p))

removes=[by[i]["url"] for i in ["k10-299","k10-334","k10-351"]]
save("exec_new.json",dict(listings=listings,updates=updates))
save("exec_removes.json",dict(remove=removes,sold={}))

for l in listings: print(l["year"],l["make"],len(l["imageUrls"]),l["url"],"seen" if norm(l["url"]) in seen else "")
def head(u):
 try:
  req=urllib.request.Request(u,method="HEAD")
  with urllib.request.urlopen(req,timeout=12) as r:return r.status,r.headers.get("Content-Type")
 except urllib.error.HTTPError as e:return e.code,""
 except Exception as e:return 0,str(e)[:80]
checks=[l["imageUrls"][j] for l in listings for j in ([0,len(l["imageUrls"])-1] if l["imageUrls"] else [])]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for u,r in zip(checks,ex.map(head,checks)):print(r,u)
