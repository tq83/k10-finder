import json
d=json.load(open('listings.json'))
L={l['id']:l for l in d['listings']}
fb1=["https://scontent-ord5-2.xx.fbcdn.net/v/t39.30808-6/936249749_122147294961020382_6480829203316235423_n.jpg?stp=dst-jpg_tt6&cstp=mx500x667&ctp=s500x667&_nc_cat=111&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=454cf4&_nc_ohc=wEzUfZx4GvwQ7kNvwFwScMu&_nc_oc=Adqh974IVPnKONartdyZM2JplG28FKbeO2cb1Rxh--mHVWhehknhc7TYc03sEdhvR_XG8Ha2KBHH2xLiJLds3nVl&_nc_zt=23&_nc_ht=scontent-ord5-2.xx&_nc_gid=Rb6-p9pj49eDkaTNF0jjrA&_nc_ss=7b3a8&oh=00_AQXBKq-p-9v0cJr3_L0F3VzhdTCBUMWru04LS_9woowYpg&oe=6B271EFA",
"https://scontent-ord5-2.xx.fbcdn.net/v/t39.30808-6/917333540_122147291949020382_3140277231249786792_n.jpg?stp=dst-jpg_tt6&cstp=mx1536x2048&ctp=s960x960&_nc_cat=100&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=946e27&_nc_ohc=2ScO6hU_bGYQ7kNvwFjrqao&_nc_oc=Adrf85Us1E4GWAcqTsNKR07FpuQPgUGskS2fAeNZoVDzIDM3a7PuzBqCAnli_51s-OM_-XkEQMPDAL7T28FTv47x&_nc_zt=23&_nc_ht=scontent-ord5-2.xx&_nc_gid=Rb6-p9pj49eDkaTNF0jjrA&_nc_ss=7b3a8&oh=00_AQX_4quTQlr0aPRZLUYDf64HsaeUVtDeOG0RdE48qEIU6A&oe=6B272693"]
fb2=["https://scontent-ord5-2.xx.fbcdn.net/v/t39.30808-6/935831818_10240491932968183_7781269036588413285_n.jpg?stp=dst-jpg_tt6&cstp=mx2048x1536&ctp=s960x960&_nc_cat=101&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=946e27&_nc_ohc=zDS7bxFxoYEQ7kNvwG75iTn&_nc_oc=AdpQA0hU2uEeT0PzKjp_JbGc9uspezUkpsWRxAt4fOGekSK0MzpB-X2I1Eez-uDgLxcdU_jEPxujbWHTL5MrUF4i&_nc_zt=23&_nc_ht=scontent-ord5-2.xx&_nc_gid=_ECieveDiYdJ_mpJUTxRWQ&_nc_ss=7b3a8&oh=00_AQVTjXDOpxqRu7D-boxIOdSk3deL-AswxNLiQuQzxwitjQ&oe=6B2725D5"]
fb3=["https://scontent-ord5-2.xx.fbcdn.net/v/t45.5328-4/958123753_1153598994127174_566621536958705588_n.jpg?stp=dst-jpg_s960x960_tt6&_nc_cat=100&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=247b10&_nc_ohc=GFxt_FGLeCoQ7kNvwGPeM9K&_nc_oc=Adp7dK7vJANiBNlM5QLl22QQDfyCP7k7XJjXOdO4cAsQ4qSPgaSTSc-1M2YB8eqVZIMgNEevl4bZtxuqAD8Kw2xk&_nc_zt=23&_nc_ht=scontent-ord5-2.xx&_nc_gid=0Rai7WqJrB8GIUGBOPXPTA&_nc_ss=7b3a8&oh=00_AQVIBVD4e5dPivzEHstuOoZaqkdWDBDMOJP-ol0zbmPXlA&oe=6B2726DA"]
new=[
dict(year=1981,make="GMC",model="1500 (K-series not confirmed)",
 trim="Lifted short bed, RELIST of k10-17 ($22,000, Oct) and k10-326 ($30,000, Dec 10) (Facebook, private seller)",
 engine="'HP LS carbureted' (seller's wording; LS swap, carbureted)",transmission="Manual",
 price=29000,priceType="ask",auctionEnd=None,mileage=None,mileageNote="1,776 shown, same figure as the October ad; not believable for a 1981 truck, so true miles unknown",
 location="Phoenix, AZ",state="AZ",lat=33.4484,lng=-112.074,source="Facebook Marketplace (private seller)",
 url="https://www.facebook.com/marketplace/item/1037288272763099/",imageUrls=fb1,
 condition=["private seller","lifted","LS swap, carbureted","manual","new oak bed","new rear gears","A/C and heat not finished","steering still needs work"],
 redFlags="Third ad for the same truck: k10-17 ($22,000, Oct 17) and k10-326 ($30,000, Dec 10) show the same 1,776 odometer, oak bed, new gears and 'HP LS carbureted' manual. Price has bounced $22k -> $30k -> $29k. The ad doesn't say it's a 4x4; confirm K (4WD) by VIN. A/C/heat unfinished and the seller says the steering needs work (a safety item on a lifted truck). Mileage is a placeholder.",
 notes="Dec 15 browser pass: listed ~22 h before the pass, $29,000 ($1,000 under the Dec 10 ad). RELIST of the same truck as k10-17 (https://www.facebook.com/marketplace/item/1149061847791066/) and k10-326 (https://www.facebook.com/marketplace/item/1189198633648484/); those older ads weren't confirmed dead, so they stay listed for now. Comps (from k10-326): a big-wheel lifted LS truck with unfinished A/C is worth ~$20-26k to most buyers, so $29k is high, and it was $22k in October. Local (Phoenix), easy to see; repeated relisting suggests room to negotiate.",
 valueRating="pricey"),
dict(year=1987,make="Chevrolet",model="Silverado (square body; 4x4 not stated)",
 trim="Square body, lifted 8in on 37s/18x12s (Facebook, private seller)",
 engine="350 TBI V8",transmission="700R automatic",price=48000,priceType="ask",auctionEnd=None,
 mileage=170000,mileageNote="170,000 per seller",location="West Haven, UT",state="UT",lat=41.2033,lng=-112.0511,
 source="Facebook Marketplace (private seller)",url="https://www.facebook.com/marketplace/item/1207640925052744/",imageUrls=fb2,
 condition=["private seller","350 TBI","700R automatic","8in lift","37in tires on 18x12 wheels","power windows and locks","A/C","3+ owners"],
 redFlags="The listing doesn't say 4x4 or V10/K10; an 8in lift on a 2WD C10 is possible, so confirm 4WD by VIN (5th char K/V) and look for a transfer case. 170k miles and 3+ owners. $48k is near the top of the budget for a TBI/700R driver.",
 notes="Dec 15 browser pass: listed ~1 day before the pass. About 10 hours' drive from Phoenix. Comps: eBay '87 V10 Silverado 6in lift 350 TBI/700R4 $28,500 ask (Garland TX); Mecum L212 '87 V10 350/auto 6in lift est. $30-40k. At $48k with 170k miles it's priced well above comparable lifted V10s.",
 valueRating="pricey"),
dict(year=1972,make="Chevrolet",model="K10",trim="Cheyenne long bed 4x4, 2in lift, Vintage Air, winch (Facebook, private seller)",
 engine="350 V8",transmission="Rebuilt TH350 automatic, NP205 transfer case, 4WD",price=16500,priceType="ask",auctionEnd=None,
 mileage=None,mileageNote="Not stated in the browser notes",location="Sanger, CA",state="CA",lat=36.708,lng=-119.556,
 source="Facebook Marketplace (private seller)",url="https://www.facebook.com/marketplace/item/1680968150344143/",imageUrls=fb3,
 condition=["private seller","350 V8","rebuilt TH350 and NP205","Dana 44 front / 12-bolt rear","2in lift","Vintage Air","winch","seller says it runs and drives great"],
 redFlags="Below the $20k floor (borderline). Long bed. Mileage, title and rust not captured; check cab corners, rockers, floors and bed. Confirm the Cheyenne trim and K VIN.",
 notes="Dec 15 browser pass: listed ~21 h before the pass. About 8 hours' drive from Phoenix. Comps: BaT '73 K10 Cheyenne $27,000 (10/29/26), BaT '74 K10 Custom Deluxe $13,750 (11/6/26), BaT '75 K10 $22,500 (9/22/26). A '72 Cheyenne 4x4 with rebuilt drivetrain and A/C at $16,500 looks like good value if the body is solid.",
 valueRating="great"),
dict(year=1987,make="Chevrolet",model="V10 (K10)",trim="Short bed 4x4, orange/tan, 6in Skyjacker lift (Mecum Kissimmee lot L212, Sun Jan 10 2027)",
 engine="350 CI V8",transmission="Automatic, 4WD",price=None,priceType="ask",auctionEnd=None,mileage=None,mileageNote="Not shown on the Mecum page",
 location="Kissimmee, FL (Mecum auction)",state="FL",lat=28.292,lng=-81.4076,source="Mecum Auctions (Kissimmee 2027)",
 url="https://www.mecum.com/lots/1185517/1987-chevrolet-k10-pickup/",
 imageUrls=["https://res.cloudinary.com/mecum/image/upload/v1797284567/auctions/FL27/1185517/774115.jpg"],
 condition=["auction","4-wheel drive","6in Skyjacker lift","20in black wheels on mud-terrain tires","new paint and interior","short bed","bed liner","tow hitch","custom sound system"],
 redFlags="Auction lot, not a buy-now ad: crosses the block Sun Jan 10, 2027 (lot L212) at Mecum Kissimmee; Mecum estimate $30,000-40,000, no bid yet. Add buyer's premium (~10%) and shipping from Florida. No VIN or mileage shown; consignor description, not verified by Mecum.",
 notes="Dec 15: new Mecum Kissimmee 2027 lot. Orange over tan. Comps: eBay '87 V10 Silverado 6in lift 350 TBI/700R4 $28,500 ask (Garland TX); BaT '86 K10 383 $37,500 (11/1/26). The estimate looks about right.",
 valueRating="fair"),
]
for k,p in (('k10-323',23333),('k10-333',11250),('k10-349',8700)):
    new.append(dict(url=L[k]['url'],price=p,priceType="bid"))
rel=" Dec 15: relisted AGAIN as https://www.facebook.com/marketplace/item/1037288272763099/ at $29,000 (tracked as a new listing). Not confirmed dead, so left in place."
for k in ('k10-17','k10-326'):
    new.append(dict(url=L[k]['url'],notes=L[k]['notes']+rel))
json.dump({"listings":new},open('new.json','w'),indent=1)
print(len(new))
