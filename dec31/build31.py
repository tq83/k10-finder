from common import *

by={l["id"]:l for l in db["listings"]}
url="https://www.craigslist.org/view/d/gillette-1973-chevy-cheyenne-k10-with/mfuwH2bQcTSF4RU2kaTiJJ"
s=open(D+"/cands/cl_gillette.html").read()
imgs=list(dict.fromkeys(re.findall(r'https://images\.craigslist\.org/[\w.\-]+_600x450\.jpg',s)))[:15]

new=dict(
 year=1973,make="Chevrolet",model="K10",
 trim="Cheyenne short bed 4x4 custom build, two-tone Marina Blue and white (titled as 1975)",
 engine="BluePrint Engines 389ci (advertised as 396) SBC stroker, 530 HP, Edelbrock Pro-Flo 4 EFI",
 transmission="Tremec TR-4050 5-speed manual, rebuilt transfer case, 4WD",
 price=45000,priceType="ask",auctionEnd=None,mileage=None,
 mileageNote="Odometer shows 10,000; not verified as total vehicle miles. Seller reports about 10,000 miles on the engine.",
 city="Gillette",location="Gillette, WY",state="WY",lat=44.2911,lng=-105.5022,
 source="Craigslist",url=url,imageUrls=imgs,imageUrl=imgs[0] if imgs else None,
 condition=["clean title","restomod","4-inch lift","5-speed manual","previous rust repair","replaced floor pan"],
 redFlags="Built from a 1973 frame, 1975 cab and 1978 bed; clean Wyoming title shows 1975. Sellers repaired frame cracking near the steering gearbox with welded braces. Front floor pan was replaced due to rust and rot; light surface rust remains on the frame and underside of the floor pan. Wiper motor broken and removed; A/C needs a recharge. Cash only; no test drives without cash in hand. Seller promises better photos after detailing.",
 notes="New Dec 31 AM. Private seller about 15 minutes south of Gillette, WY, posted on Craigslist Phoenix on Dec 30, 2026. $45,000, reasonable offers welcome. Hedman longtube headers, custom 3-inch exhaust, complete rewiring, 46-gallon bed-mounted fuel cell, Dakota Digital gauges, 33-inch BFG KO2 tires, 4.10 gears, limited-slip rear, new brakes and steering parts, restored Rallye wheels, factory A/C converted to R134a, reproduction interior, repaint with minor chips. Seller says receipts and repair photos are available.",
 valueRating="pricey",
 valueReason="High relative to sold comps, though the build is extensive. On BaT, a 1975 K10 Cheyenne sold for $35,250 (Oct 3, 2026), a 1976 K10 stepside for $33,000 (Oct 1, 2026), and a 1977 K10 Silverado for $32,500 (Dec 11, 2026). The modified frame and mixed-year title argue for negotiating toward roughly $37,000-$40,000."
)
new["redFlags"]=new["redFlags"].replace("Sellers repaired","Seller repaired")

def upd(i,**kw):
 return dict(url=by[i]["url"],**kw)

listings=[
 new,
 upd("k10-415",price=22000,priceType="bid",auctionEnd="2027-01-06T11:02:00-07:00",
     valueReason="Current bid is still below comparable sales: 1972 K10s sold for $25,025 (Hagerty, Nov 25, 2026) and $25,250 (BaT, Nov 6, 2026). Dec 31: bid rose from $16,000 to $22,000."),
 upd("k10-382",price=19760,priceType="ask",
     notes=by["k10-382"]["notes"]+" Dec 31: price cut $21,000 → $19,760 OBO.",
     valueRating="great",
     valueReason="At $19,760 OBO this is below other current asks for mid-1970s K10s, such as k10-394, a 1974 K10 Silverado asking $26,500 in Tucson. It is a working truck for a mechanically minded buyer."),
 upd("k10-385",price=39500,priceType="ask",
     notes=by["k10-385"]["notes"]+" Dec 31: price cut $49,500 → $39,500 or Best Offer.",
     valueRating="fair",
     valueReason="At $39,500, down from $49,500, it is closer to recent sales of 1975 K10s: $35,250 for a 1975 K10 Cheyenne on BaT (Oct 3, 2026). Still a premium unless the frame-off restoration is documented."),
 upd("k10-388",price=None,priceType="ask",
     notes=by["k10-388"]["notes"]+" Dec 31: still listed as for sale, but the price is no longer shown (Contact Seller); previously $32,500.",
     redFlags="Dec 31: no price is shown now (Contact Seller); previously $32,500. "+by["k10-388"]["redFlags"],
     valueReason="No asking price shown as of Dec 31, 2026; previously $32,500."),
]
save("exec_new.json",dict(listings=listings,comps=[]))
save("exec_removes.json",dict(remove=[by["k10-346"]["url"]],sold={}))

def head(u):
 try:
  req=urllib.request.Request(u,method="HEAD")
  with urllib.request.urlopen(req,timeout=12) as r:return r.status,r.headers.get("Content-Type")
 except urllib.error.HTTPError as e:return e.code,""
 except Exception as e:return 0,str(e)[:80]
print("new in seen",norm(url) in seen,"images",len(imgs))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for u,r in zip(imgs,ex.map(head,imgs)):
  if r[0]!=200:print("image problem",r,u)
print(head(imgs[0]))
