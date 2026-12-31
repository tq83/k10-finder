from common import *
from bs4 import BeautifulSoup
from datetime import datetime,timezone,timedelta
by={l["id"]:l for l in db["listings"]}
meta=load("cands/meta.json")
imgs=load("images_today.json")

bat_url=meta["bat_1970"]["url"]
st,f,b=fetch(bat_url)
if st==200:
 open(D+"/cands/bat_1970.html","w").write(b)
else:
   b=open(D+"/cands/bat_1970.html").read()
bt=text(b)
m=re.search(r"Current Bid:\s*USD\s*\$([\d,]+)",bt)
batbid=int(m.group(1).replace(",",""))
x=next(x for x in load("bat_all.json") if x["url"]==bat_url)
end=datetime.fromtimestamp(x["timestamp_end"],timezone(timedelta(hours=-7))).isoformat()

soup=BeautifulSoup(b,"html.parser")
g=soup.find(id="bat_listing_page_photo_gallery")
gs=str(g) if g else b
batimgs=list(dict.fromkeys(re.findall(r'https://bringatrailer\.com/wp-content/uploads/[^\s"\'<>()\\,]+?\.(?:jpe?g|png|webp)',html.unescape(gs),re.I)))
if not batimgs:batimgs=imgs["bat_1970"]
# Deduplicate resized variants
uniq=[];keys=set()
for u in batimgs:
 base=u.rsplit("/",1)[-1]
 k=re.sub(r"-\d+x\d+(?=\.)","",base)
 k=k.split("-scaled")[0]
 if k in keys:continue
 keys.add(k);uniq.append(u)
batimgs=uniq[:15]

def ccimgs(i):
 return [u for u in imgs["cc_"+i] if "-std." in u][:15]

four=html.unescape(open(D+"/cands/fb_1971.html").read().replace("\\/","/"))
fbimgs=list(dict.fromkeys(re.findall(r'https://www\.fourbieexchange\.com/storage/uploads/9474/[^\s"<>\\]+?\.(?:jpg|jpeg|png|webp)',four)))[:15]

bj=next(a for a in load("bj_relevant.json") if str(a["item_id"])=="307897")
bjimgs=list(dict.fromkeys([bj["main_image_url"]]+[z["image_url"] for z in bj["images"] if z.get("image_url")]))[:15]

listings=[
dict(year=1985,make="GMC",model="K1500",trim="Sierra Classic 4x4 diesel, two-tone blue",
 engine="6.2L diesel V8 (appears stock)",transmission="700R4 automatic / NP208 transfer case",
 price=19900,priceType="ask",auctionEnd=None,mileage=113943,mileageNote="113,943 shown; listing does not verify total mileage",
 city="Holland",location="Holland, MI",state="MI",lat=42.7875,lng=-86.1089,
 source="ClassicCars.com (4-Wheel Classics, dealer, stock 26078)",url=meta["cc_2148072"]["url"],imageUrls=ccimgs("2148072"),
 condition=["rust-free per dealer","original interior","repaint","diesel","two owners"],
 redFlags="Slow 3.08 gears with 32-inch tires. Cracked dash (covered); cruise control inoperative. Title status not stated. Spent its life in Washington and Idaho.",
 notes="VIN 2GTEK14C8F1517926. Two-owner Pacific Northwest truck, recently repainted in original Light Blue Metallic and Midnight Blue. Dealer found no rust issues. Transmission rebuilt about 10,000 miles ago per previous owner's log; new A/C compressor; working 4WD; factory Rally wheels.",
 valueRating="great",valueReason="Good value for a documented-condition driver: a 1985 GMC K1500 Sierra Classic sold for $17,000 on BaT (Nov 16, 2026), and a 1986 GMC K1500 Sierra Classic for $32,500 (Aug 31, 2026). The diesel and tall gearing limit its appeal."),
dict(year=1970,make="Chevrolet",model="K10",trim="Custom Pickup 4x4, black with red interior",
 engine="350ci V8, overhauled over a decade ago",transmission="Turbo Hydramatic 3-speed automatic / dual-range transfer case",
 price=batbid,priceType="bid",auctionEnd=end,mileage=None,mileageNote="29k shown on rolled-over five-digit odometer; true mileage unknown",
 city="Helena",location="Helena, MT",state="MT",lat=46.6824,lng=-112.112,
 source="Bring a Trailer",url=bat_url,imageUrls=batimgs,
 condition=["clean title","repaint","TMU","Montana truck","No Reserve"],
 redFlags="True mileage unknown. Montana truck; listing doesn't describe current rust, and the right outer rocker was previously replaced. Engine overhaul and black refinish are over a decade old.",
 notes="Chassis KE140S158538. Private seller; clean Montana title in seller's name. Factory black, later refinished. Later front disc brakes, 33-inch tires (2024), retrimmed bench seat (2024), transfer case seals replaced for sale. No Reserve.",
 valueRating="fair",valueReason="Current bid is early and well below comparable sales: 1972 K10s sold for $25,025 (Hagerty, Nov 25, 2026) and $25,250 (BaT, Nov 6, 2026). Bidding has a week left."),
dict(year=1986,make="Chevrolet",model="K10",trim="Custom short bed 4x4, tan (Barrett-Jackson Scottsdale 2027)",
 engine="350ci V8",transmission="4-speed manual, 4x4",
 price=None,priceType="bid",auctionEnd=None,mileage=None,mileageNote="Not listed by Barrett-Jackson",
 city="Scottsdale",location="Scottsdale, AZ (Barrett-Jackson Jan 23-31, 2027)",state="AZ",lat=33.6352,lng=-111.9082,
 source="Barrett-Jackson (Scottsdale 2027, No Reserve)",url=f'https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/{bj["slug"]}',imageUrls=bjimgs,
 condition=["bare-frame build","lift","4-speed manual","A/C","No Reserve"],
 redFlags="No Reserve; no bid or estimate posted. Mileage, current rust and title details not listed. Heavily modified with one-ton off-road suspension and 35-inch tires.",
 notes="New Barrett-Jackson lot ID 307897, status Available. VIN 1GCEK14NXGJ174691. Tan short bed; built from a bare frame. 4-inch Rough Country lift, 20-inch wheels, Hedman headers, dual Flowmaster exhaust, refurbished interior, Vintage Air. Scottsdale auction Jan 23-31, 2027; specific run time not listed.",
 valueRating="fair",valueReason="No price yet. Comparable Barrett-Jackson 2026 sales: a lifted custom 1985 K10 sold for $35,200 (not-actual-miles title), and a body-off restored 1986 GMC K1500 for $66,000."),
dict(year=1987,make="Chevrolet",model="V10",trim="Short Bed 4x4, red over burgundy-red",
 engine="350ci small-block V8",transmission="3-speed automatic, 4x4",
 price=49000,priceType="ask",auctionEnd=None,mileage=None,mileageNote="13,721 shown; not verified (Classic.com marked an earlier ad TMU)",
 city="Caledonia",location="Caledonia, WI",state="WI",lat=42.8078,lng=-87.9242,
 source="ClassicCars.com (Gateway Classic Cars of Milwaukee, dealer, stock 1883-MWK)",url=meta["cc_2147916"]["url"],imageUrls=ccimgs("2147916"),
 condition=["repaint not stated","red over red","all-terrain tires","TMU"],
 redFlags="Repeated relist at the same $49,000. Earlier ad was marked sold Nov 22, 2026; k10-286 was removed Dec 21, 2026. Ask about the failed or withdrawn sales. Generic description; rust, paint history and title not stated. Mileage unverified.",
 notes="RELIST, same price: same VIN 1GCEV14K3HF379478 and Gateway stock 1883-MWK as removed k10-286 (ClassicCars.com CC-2127955, $49,000) and earlier k10-32 (CC-2115371). Cross-listed by Gateway at https://www.gatewayclassiccars.com/vehicles/mwk/1883/1987-chevrolet-v10.",
 valueRating="pricey",valueReason="Pricey: a 1987 V10 Silverado short bed sold for $46,000 on BaT (Nov 28, 2026); another 1987 V10 Silverado sold for $42,900 at Barrett-Jackson (Jan 2025)."),
]
listings[3]["condition"]=["raised 4x4 stance","red over red","all-terrain tires","TMU"]

for l in listings:
 l["title"]=f'{l["year"]} {l["make"]} {l["model"]}'
 l["imageUrl"]=l["imageUrls"][0] if l["imageUrls"] else None

l=by["k10-105"]
updates=[
 dict(url=by["k10-105"]["url"],price=40000),
 dict(url=by["k10-285"]["url"],price=29995),
]
save("exec_new.json",dict(listings=listings+updates,comps=[]))
save("exec_removes.json",dict(remove=[],sold={}))

onlyseen=set()
for line in seen_lines:
 mm=re.search(r"https?://\S+",line)
 if mm:onlyseen.add(norm(mm.group(0)))
for l in listings:
 print(l["title"],l["price"],l["auctionEnd"],"images",len(l["imageUrls"]),"in seen file",norm(l["url"]) in onlyseen,l["url"])
 print(l["imageUrls"][:2])

def head(u):
 try:
  req=urllib.request.Request(u,method="HEAD")
  with urllib.request.urlopen(req,timeout=12) as r:return r.status,r.headers.get("Content-Type")
 except urllib.error.HTTPError as e:return e.code,""
 except Exception as e:return 0,str(e)[:80]
checks=[l["imageUrls"][j] for l in listings for j in ([0,len(l["imageUrls"])-1] if l["imageUrls"] else [])]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for u,r in zip(checks,ex.map(head,checks)):print(r,u)
