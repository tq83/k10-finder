import json
d=json.load(open('new_dec7_exec.json'))
B="https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/"
CDN="https://barrettjacksoncdn.azureedge.net/staging/carlist/items/fullsize/cars/"
def imgs(i,e): return [f"{CDN}{i}/{n}.{e}" for n in ("Front_3-4_Web","Rear_3-4_Web","Interior_Web","Engine_Web")]
AUC="Auction lot, not a buy-now ad: crosses the block at Barrett-Jackson Scottsdale, Jan 23-31, 2027 (day/lot number not posted yet). No Reserve, no estimate; add the buyer's premium."
def bj(slug,i,e,year,make,model,trim,engine,trans,cond,flags,notes,mnote="Not stated by Barrett-Jackson"):
    return dict(make=make,price=None,priceType="ask",auctionEnd=None,mileage=None,location="Scottsdale, AZ (Barrett-Jackson, WestWorld)",state="AZ",lat=33.6386,lng=-111.8865,
      source="Barrett-Jackson (Scottsdale 2027, No Reserve)",year=year,model=model,trim=trim,engine=engine,transmission=trans,mileageNote=mnote,
      url=B+slug,imageUrls=imgs(i,e),condition=cond,redFlags=AUC+" "+flags,notes=notes,valueRating="fair")
new=[
 bj("1987-chevrolet-k1500-custom-pickup-304808",304808,"jpg",1987,"Chevrolet","K1500 (V10)","Silverado Short-Bed 4x4 (stock-appearing)","350ci V8","Automatic, 4WD",
    ["stock-appearing","short bed","PS/PB","A/C"],
    "Very thin description (3 lines): no restoration, rust, paint or mileage info. Inspect in person at WestWorld.",
    "VIN 1GCEV14K7HS121889 ('V' = 1987 4WD half-ton, K = 350). BJ status 'Available'. Closest to stock of the new BJ lots. Comps: BJ Scottsdale Jan 2025 '87 K10 Silverado TBI, 4in lift, sold $42,900; BaT Nov 2026 '87 V10 Silverado SB sold $46,000. Likely ~$30-45k hammer."),
 bj("1980-chevrolet-k10-custom-pickup-304796",304796,"jpeg",1980,"Chevrolet","K10","Custom Pickup 4x4 (frame-off, 454)","454ci V8 (~400hp dyno)","3-speed automatic, 4WD",
    ["frame-off restoration (<3 yrs ago)","454 big-block","35in tires","manual locking hubs","dual tanks","Vintage Air","Dakota Digital gauges","new interior"],
    "VIN CKD14AF372716 reads oddly (K = 4WD present, but engine/series digits don't decode cleanly; verify against title). No mileage, paint or rust details.",
    "BJ status 'Available'. Carbureted big-block, not an LS build. Comps: BJ 2026 lot 147.1 '85 K10 350/T400 6in lift sold $35,200; BJ 2026 '86 GMC K1500 350/4-spd body-off sold $66,000. Plausible ~$35-55k."),
 bj("1978-chevrolet-k10-custom-pickup-305568",305568,"jpg",1978,"Chevrolet","K10","Custom Pickup 4x4 (docketed 1978; description says 1987)","Fuel-injected 350ci V8","4-speed manual, 4WD",
    ["restored","Victory Red","4in Superlift + Fox","35in Cooper on Raceline 16x10","manual hubs","new Posi rear","dual tanks","2,000 mi since restoration"],
    "YEAR MISMATCH: docket title says 1978, the description says 1987, VIN shows 'N/A', and the photo shows an '85-'87 grille. Confirm title year and VIN before bidding.",
    "BJ status 'Available'. Long bed. Comps: BJ 2026 '85 K10 350/T400 6in lift $35,200; BJ Jan 2025 '87 K10 Silverado TBI 4in lift $42,900. Plausible ~$30-45k.",
    mnote="2,000 miles since restoration (BJ); total not stated"),
 bj("1978-chevrolet-k10-custom-pickup-305136",305136,"jpeg",1978,"Chevrolet","K10","Short-Bed Custom Pickup 4x4 (frame-off)","383ci stroker V8, AFR heads, carbureted","TH350 automatic, NP205 transfer case",
    ["frame-off restoration","383 stroker","Rough Country lift + Bilstein","Raceline Ryno beadlocks, 33in","Sand Tan paint","A/C","factory-style black interior"],
    "Built on the same template as lots 304603/305138 (same seller style). Racing cam. No mileage/rust details.",
    "VIN CKL148F312807 (K = 4WD, L = 350 originally). BJ status 'Available'. Comps: BaT Nov 2026 '86 K10 383 stroker sold $37,500; BJ 2026 '83 K10 5.3 LS 4in lift $33,000; frame-off builds can run higher (BJ '86 GMC frame-off $66,000). Borderline, ~$40-55k."),
 bj("1985-gmc-k1500-custom-pickup-304909",304909,"jpeg",1985,"GMC","K1500","Sierra Classic Short-Bed 4x4 (frame-off) - likely CONVERSION","Chevrolet 350ci V8, Hedman headers","Automatic with overdrive, 4WD",
    ["frame-off restoration","blue/white two-tone","4in Rancho lift","315/70R17 on aluminum wheels","A/C, PW/PL","emissions certificate included"],
    "VIN 2GTDC14H0F1533395 has 'C' in the 5th position = factory 2WD C1500, so this is very likely a 4x4 CONVERSION sold as a K1500 (verify title wording). AutoCheck: minor accident reported 10/08/2009.",
    "BJ status 'Available'. Conversions sell below true K trucks (BaT '72 C10 4x4 conversion $19,500). Comp: BJ 2026 '85 K10 350/T400 6in lift $35,200. Likely ~$25-40k."),
 bj("1986-chevrolet-k10-custom-pickup-304603",304603,"jpeg",1986,"Chevrolet","K10","Short-Bed Custom Pickup 4x4 (frame-off, LS swap)","5.3L LS V8, BTR Stage 2 cam, Holley Sniper EFI","4L60E automatic, NP208 transfer case",
    ["frame-off restoration","LS swap","4in Rough Country lift","KMC beadlocks, 33in","black/white two-tone","Cognac leather bench","PW/PL"],
    "AutoCheck: title issued 7/31/2001 as NOT ACTUAL MILES. Borderline for the $50k cap.",
    "VIN 1GCEK14H8GJ164333 (K = 4WD). BJ status 'Available'. Comps: BJ 2026 lot 156 '83 K10 5.3 LS 4in lift sold $33,000; BJ 2026 frame-off 6.2 builds ('79 $82,500, '76 $83,600) went far higher. Borderline ~$40-60k.",
    mnote="Not stated; AutoCheck shows a Not Actual Miles title (2001)"),
 bj("1986-chevrolet-k10-custom-pickup-305138",305138,"jpeg",1986,"Chevrolet","K10","Short-Bed Custom Pickup 4x4 (frame-off, LS swap)","5.3L LS V8, BTR Stage 3 cam, Holley Sniper EFI","4L60 automatic, NP208 transfer case",
    ["frame-off restoration","LS swap","Rough Country lift","KMC Grenade beadlocks, 33in","Cacti Green/white","Powder Gray custom seat"],
    "AutoCheck: accident reported 08/26/1995. Borderline for the $50k cap.",
    "VIN 1GCEK14H3GJ170881 (K = 4WD). BJ status 'Available'. Sister build to 304603. Comps: BJ 2026 '83 K10 5.3 LS 4in lift $33,000 vs frame-off 6.2 builds $82,500-$83,600. Borderline ~$40-60k."),
]
ebay=dict(make="GMC",year=1985,model="Sierra 1500 (K1500)",trim="Sierra 1500 4x4, \"GM Crate Motor, Just Restored\"",engine="GM crate V8 (displacement not confirmed)",transmission="Automatic",
  price=39990,priceType="bid",auctionEnd=None,mileage=46023,mileageNote="46,023 shown; not confirmed as actual miles",
  location="Location not confirmed (eBay seller vacarguys2)",state=None,lat=None,lng=None,source="eBay Motors (seller vacarguys2)",
  url="https://www.ebay.com/itm/880178172017",imageUrls=["https://i.ebayimg.com/images/g/GLAAAeSwpm5q64US/s-l1600.webp"],
  condition=["just restored (seller)","GM crate motor","clean title","automatic"],
  redFlags="Auction: starting bid $39,990, 0 bids; Buy It Now $49,990. About 4 days left as of Mon Dec 7 morning (~Fri Dec 11), exact end time, location and 4x4 hardware not confirmed (eBay page wouldn't load for the web check; details from browser pass). Crate motor = not original engine.",
  notes="Comps: BaT Aug 2026 '86 GMC K1500 Sierra Classic sold $32,500; BaT Nov 2026 '85 K1500 Sierra Classic (no reserve) $17,000; BJ 2026 '86 GMC K1500 frame-off sold $66,000. Opening bid is already at the high end for an unproven restoration; BIN $49,990 is pricey.",
  valueRating="pricey")
d['listings'] += new+[ebay]
d['comps']=[
 dict(year=1985,trim="K10 Custom 4x4, 350/T400, 6in lift, NAM title (BJ Scottsdale lot 147.1, No Reserve)",soldPrice=35200,soldDate="2026-01-20",mileage=None,mileageNote="Not actual miles",source="Barrett-Jackson",url="https://hypercars.io/listing/1985-chevrolet-c-k-3rd-gen-12776065"),
 dict(year=1983,trim="K10 Custom Long Bed 4x4, 5.3 LS, 4in lift (BJ Scottsdale lot 156)",soldPrice=33000,soldDate="2026-01-20",mileage=None,mileageNote="TMU",source="Barrett-Jackson",url="https://www.classic.com/a/barrett-jackson-scottsdale-2026-en8PJ1n/lots/1983-chevrolet-k10-long-bed-pickup-pzmmR1W"),
 dict(year=1986,trim="GMC K1500 Custom SB 4x4, new 350/4-spd, body-off restoration, 4in lift (BJ Scottsdale)",soldPrice=66000,soldDate="2026-01-20",mileage=None,mileageNote="mileage inconsistency per CARFAX",source="Barrett-Jackson",url="https://hypercars.io/listing/1986-gmc-squarebody-c-k-12776060"),
 dict(year=1987,trim="K10 (V10) Silverado 4x4, TBI 350, 4in lift (BJ Scottsdale)",soldPrice=42900,soldDate="2025-01-26",mileage=None,mileageNote="",source="Barrett-Jackson",url="https://hypercars.io/listing/1987-chevrolet-squarebody-c-k-13228725"),
]
json.dump(d,open('new.json','w'),indent=2)
print(len(d['listings']),len(d['comps']))
