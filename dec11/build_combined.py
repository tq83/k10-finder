import json,re
B='/workspace/k10-dashboard/'
d=json.load(open(B+'new_dec10_exec.json'))
db=json.load(open(B+'listings.json'))
by={L['id']:L for L in db['listings']}
t=open(B+'browser_dedupe_dec10.txt').read().splitlines()
ph=lambda n: re.search(r'(https://scontent\S+)',t[n-1]).group(1)
fb74=[ph(18),ph(19),ph(20)]   # photo 1 (line 17) already 403 on download test
fb81=[ph(29),ph(30)]
fb79=[ph(38),ph(39)]
new=[]
new.append(dict(year=1974,make="Chevrolet",model="K10",trim="'Super Cheyenne' (Super 10) short bed 4x4, red, lifted custom",
 engine="350 V8 (headers, aluminum intake, 4-bbl)",transmission="4-speed manual per description (FB field says Automatic; confirm)",
 price=37500,priceType="ask",auctionEnd=None,mileage=None,mileageNote="1,234 shown, a placeholder or rebuilt-engine figure; true miles unknown",
 location="Tucson, AZ",state="AZ",lat=32.2226,lng=-110.9747,source="Facebook Marketplace (private seller)",
 url="https://www.facebook.com/marketplace/item/1714795353319723/",imageUrls=fb74,
 condition=["lifted","35in mud tires on 26x15.5 polished American Force wheels","headers, aluminum intake, 4-bbl","power brakes","black bench seat","chrome bumpers","private seller"],
 redFlags="TRANSMISSION CONFLICT: the FB field says automatic, but the description says 4-speed manual; confirm in person. Mileage is a placeholder. 26in wheels on 35s are a show stance that's hard on steering/axles and rides poorly. No title, rust or VIN info captured; check the VIN for a real K (CKY/CKL...). The photo set looks like it was shot somewhere grassy/humid, not Tucson; confirm the truck is actually local before driving down. 'Super Cheyenne' is a trim badge; verify by SPID/build sheet if it matters to you.",
 notes="Dec 10 browser pass: listed ~2 hours before the pass, seller Johnathan Musgrove (individual), no 'was' price. 9 photos captured (3 saved; the browser listed 4 full URLs and the first had already expired). Comps: BaT '73 K10 Cheyenne $27,000 (10/29/26), BaT '75 K10 Cheyenne $35,250 (10/3/26), BaT '74 K10 Custom Deluxe $13,750 (11/6/26), Hagerty '72 K10 350/4-spd $25,025 (11/25/26). For a lifted big-wheel custom with unknown miles, fair is ~$25-32k; $37,500 is an opening ask. Tucson is ~1.75 hr from Phoenix.",
 valueRating="pricey"))
new.append(dict(year=1981,make="GMC",model="K10 (1500)",trim="Stepside short bed 4x4, freshly painted red, 10in lift",
 engine="'HP LS carbureted' (seller's wording; LS swap, carbureted)",transmission="Manual",
 price=30000,priceType="ask",auctionEnd=None,mileage=None,mileageNote="555 shown, a placeholder; true miles unknown",
 location="Phoenix, AZ",state="AZ",lat=33.4484,lng=-112.074,source="Facebook Marketplace (private seller)",
 url="https://www.facebook.com/marketplace/item/1189198633648484/",imageUrls=fb81,
 condition=["10in lift","37in tires on 24x14 wheels","new oak bed","fresh red paint","manual","clean title, paid off (seller)","private seller"],
 redFlags="LIKELY RELIST of tracked k10-17 (same '81 GMC stepside: 'HP LS carbureted', manual, 24x14 wheels on 37s, new oak bed, Phoenix), which was white at $22,000 in October. It's now painted red and asking $8,000 MORE, from a seller account that joined Facebook in 2026. Vintage Air isn't finished (seller has the parts), and the seller says the steering could use better mods; a 10in lift on 37s with stock-style steering is a safety item. Mileage is a placeholder. Confirm it's a real K (4x4) by VIN.",
 notes="Dec 10 browser pass: listed ~13 h before the pass, seller Ken Kuban (individual, joined FB 2026), no 'was' price. Relist/repaint of k10-17 (FB 1149061847791066, $22,000, white, first seen Oct 17); the old ad was not re-checked. Comps: BaT '80 K1500 High Sierra $12,750 (10/23/26), BaT '86 GMC K1500 Sierra Classic $32,500 (8/31/26), BaT '86 K10 383 $37,500 (11/1/26). A big-wheel lifted LS stepside with unfinished A/C is worth ~$20-26k to most buyers; $30k is high, and it was $22k two months ago. Local (Phoenix), so easy to see.",
 valueRating="pricey"))
new.append(dict(year=1979,make="Chevrolet",model="K10",trim="Custom Deluxe short bed 4x4, brown, 8in Super Lift",
 engine="V8 (not stated)",transmission="Automatic",price=28500,priceType="ask",auctionEnd=None,
 mileage=150000,mileageNote="150,000 (seller-stated)",location="Las Vegas, NV",state="NV",lat=36.1716,lng=-115.1391,
 source="Facebook Marketplace (private seller)",url="https://www.facebook.com/marketplace/item/1074552849023214/",imageUrls=fb79,
 condition=["8in Super Lift","37x14.50 Toyo M/T on Mickey Thompson wheels","Yukon 4.11 gears","rebuilt front end","rear disc swap","needs minor repairs (seller)","private seller"],
 redFlags="'Needs minor repairs' (seller has parts to finish it), engine not stated. The seller's FB account joined in 2026, and the main photo looks like it was taken in a green, grassy, humid area rather than Las Vegas: verify the truck is really in NV (video call / in-person) and never send a deposit sight unseen. 8in lift on 37s: check steering, driveline angles and brake work. Las Vegas is ~5 hr from Phoenix.",
 notes="Dec 10 browser pass: listed 'a day ago', $28,500 OBO, seller Curt Buettner (individual), no 'was' price. 8 photos captured (2 full URLs saved). Comps: BaT '79 K10 Custom Deluxe 350/auto $18,000 (11/19/26), BaT '77 K10 lifted $28,500 (11/29/26), BaT '78 K10 Silverado $20,000 (9/24/26). A 150k-mile lifted Custom Deluxe that still needs work is fair at ~$18-24k; $28.5k OBO leaves room to negotiate.",
 valueRating="pricey"))
mec="https://res.cloudinary.com/mecum/image/upload/v1796663854/auctions/FL27/1184772/292664.jpg"
new.append(dict(year=1979,make="Chevrolet",model="K10",trim="Stepside 4x4, fresh nut-and-bolt restoration, silver (Mecum Kissimmee lot L239, Sun Jan 10 2027)",
 engine="BluePrint Engines 383 stroker crate V8, 479 hp",transmission="4-speed manual, 4WD",price=None,priceType="ask",auctionEnd=None,
 mileage=None,mileageNote="Not shown on the Mecum page",location="Kissimmee, FL (Mecum auction)",state="FL",lat=28.292,lng=-81.4076,
 source="Mecum Auctions (Kissimmee 2027)",url="https://www.mecum.com/lots/1184772/1979-chevrolet-k10-pickup/",imageUrls=[mec],
 condition=["fresh nut-and-bolt restoration","383 stroker crate (479 hp)","4-speed manual","6in Rough Country lift","stepside","37in Toyo Open Country on 15in polished Mickey Thompson","wood bed","back-up camera, custom stereo","auction"],
 redFlags="Auction lot, not a buy-now ad: crosses the block Sun Jan 10, 2027 (lot L239) at Mecum Kissimmee; Mecum estimate $35,000-45,000, plus buyer's premium (~10%) and shipping from Florida. No VIN, mileage or restoration shop/photos documentation shown. Consignor-provided description; Mecum doesn't verify. 6in lift on 37s.",
 notes="New Mecum Kissimmee 2027 lot (Dec 10). Silver over black. Comps: BaT '76 K10 Custom Deluxe Stepside $33,000 (10/1/26), BaT '86 K10 383 stroker $37,500 (11/1/26), BaT '70 K10 modified 355/6in lift $45,750 (11/20/26). The estimate looks right; with premium it could land at or just over the $50k cap.",
 valueRating="fair"))
bj="https://barrettjacksoncdn.azureedge.net/staging/carlist/items/fullsize/cars/306112/"
new.append(dict(year=1979,make="Chevrolet",model="K10",trim="Custom short bed 4x4, two-tone red/white, 4in lift (Barrett-Jackson Scottsdale 2027, No Reserve)",
 engine="454ci big-block V8, aluminum radiator, dual electric fans, 3in true dual Flowmaster",transmission="TH350 3-speed automatic, NP205 transfer case",
 price=None,priceType="ask",auctionEnd=None,mileage=None,mileageNote="Not stated by BJ",
 location="Scottsdale, AZ (Barrett-Jackson, WestWorld)",state="AZ",lat=33.6386,lng=-111.8865,source="Barrett-Jackson (Scottsdale 2027, No Reserve)",
 url="https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/1979-chevrolet-k10-custom-pickup-306112",
 imageUrls=[bj+n+"_Web.jpeg" for n in ("Front_3-4","Rear_3-4","Interior","Engine")],
 condition=["454 big-block","TH350/NP205","4in lift","refreshed two-tone red/white paint, new trim, chrome bumpers","33in Mickey Thompson Baja Legend MTZ on 16x12 MT Canyon wheels","refreshed interior: bench, carpet, headliner, dash pad","PS/PB","RetroSound Bluetooth","auction"],
 redFlags="Auction lot, not a buy-now ad: Barrett-Jackson Scottsdale, Jan 23-31, 2027 (day not posted; classic.com showed it as Lot 1085). No Reserve, no estimate; add BJ's buyer's premium. 'Refreshed' paint/interior, not a frame-off; no mileage, rust or build documentation. 454 + TH350 on 16x12s: check cooling and that the TH350 is built for the big-block.",
 notes="VIN CKL149F445836 (K = 4WD; engine code L reads as a factory 350, so the 454 is likely a swap; F = Flint). This is the 'Lot 1085' '79 K10 seen on classic.com's BJ 2027 page; BJ docket ID 306112 confirmed Dec 10. Comps: BJ 2026 '85 K10 350/6in lift $35,200, BJ 2026 '83 K10 LS long bed $33,000, BaT '72 K10 454/4-spd $25,250 (11/6/26). Likely ~$28-40k with premium. Local (WestWorld), so you can inspect it before bidding.",
 valueRating="fair"))
# tracked updates
def upd(i,extra,**kw):
    L=by[i]; r=dict(url=L['url'],notes=(L.get('notes') or '')+' '+extra); r.update(kw); return r
new+=[
 upd('k10-311',"Dec 10 browser check: ACTIVE, opening bid $39,990 with 0 bids, Buy It Now $49,990 ($500 deposit), 46,023 mi, automatic, clean title. Ends Fri Dec 11 10:25 AM AZ (extended bidding on). Seller vacarguys2 (1,127 feedback, 100%).",
     price=39990,priceType="bid",auctionEnd="2026-12-11T10:25:00-07:00"),
 upd('k10-17',"Dec 10: LIKELY RELISTED/REPAINTED as a new FB ad (https://www.facebook.com/marketplace/item/1189198633648484/), now red with a 10in lift, $30,000 (up $8,000), seller Ken Kuban (joined FB 2026). This old ad wasn't re-checked; remove it once the browser confirms it's gone."),
 upd('k10-31',"Dec 10: also on eBay as item 147722035509 (https://www.ebay.com/itm/147722035509), GR Auto Gallery Detroit, $34,900 OBO, 124 mi; no price change vs GR's site."),
 upd('k10-290',"Dec 10: also on eBay as item 147720854515 (https://www.ebay.com/itm/147720854515), GR Auto Gallery Indianapolis, $39,900 OBO, 66,605 mi; same as GR's own $39,900."),
 upd('k10-212',"Dec 10: eBay relist as item 257892388566 (https://www.ebay.com/itm/257892388566), Gearhead Classics, still $47,999 OBO, 62,385 mi; no price change."),
 upd('k10-278',"Dec 10: also on Fast Lane's own site as stock 4694 (https://www.fastlanecars.com/vehicles/4694/1983-chevrolet-k-10), $49,995, and on eBay as relist 820442342909; no price change."),
 upd('k10-99',"Dec 10: confirmed same truck as Gateway Philadelphia stock 2161-PHY (https://www.gatewayclassiccars.com/vehicles/phy/2161/1985-chevrolet-k10), VIN 1GCEK14H4FF324855, 305/700R4, A/C, PW/PL, still $26,000."),
 upd('k10-87',"Dec 10: confirmed same truck as Gateway St. Louis stock 10050-STL (https://www.gatewayclassiccars.com/vehicles/stl/10050/1968-chevrolet-k10), 307 V8 / 4-speed per Gateway copies, still $49,000."),
]
d['listings']+=new
json.dump(d,open(B+'new_dec10_combined.json','w'),indent=2)
print(len(d['listings']),len(d.get('comps',[])))
