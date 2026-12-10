import json,re,html
B="https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/"
CDN="https://barrettjacksoncdn.azureedge.net/staging/carlist/items/fullsize/cars/"
s=open('bat_1970-chevrolet-k10-pickup-29.html',errors='ignore').read()
m=re.search(r'data-gallery-items=(["\'])(.*?)\1',s,re.S)
bat70=[x['large']['url'].split('?')[0] for x in json.loads(html.unescape(m.group(2)))][:15]
new=[
 dict(year=1970,make="Chevrolet",model="K10 (C10 4x4 conversion)",trim="Pickup 4x4 4-Speed, metallic gray, long-term 4WD conversion (BaT, dealer, reserve)",
  engine="Overhauled 350ci V8 (aftermarket cam/top end, AFR valve covers, aluminum radiator)",transmission="4-speed manual, dual-range transfer case, Mile Marker locking hubs",
  price=None,priceType="bid",auctionEnd="2026-12-16T12:19:00-07:00",
  mileage=None,mileageNote="95k shown on 5-digit odometer; dealer says ~3k miles since the build. Total mileage unknown (TMU)",
  location="Spicewood, TX",state="TX",lat=30.3864,lng=-98.0483,source="Bring a Trailer (dealer CCM72, reserve)",
  url="https://bringatrailer.com/listing/1970-chevrolet-k10-pickup-29/",imageUrls=bat70,
  condition=["4WD conversion of a factory C10 (per BaT)","overhauled 350 w/ aftermarket cam","4-speed + dual-range t-case","clutch/pressure plate replaced","replacement bed panels","metallic gray repaint","new bumpers/handles/badges/lights","15in alloys, 33x12.50 Cooper STT Pro","PS, power front discs, dual steering stabilizers","black vinyl bench","receiver hitch, tow mirrors, tube steps"],
  redFlags="Born 2WD: VIN CE140B159311 (E = 2WD) shown on a REPRODUCTION tag, and the seller can't locate a frame VIN stamp. Sold on a New York registration (NY uses registration, not a title, for pre-1973 vehicles), so check title transfer in AZ. Cargo light, interior lights, and horn don't work; quarter vents need service. Has a reserve; no bids yet.",
  notes="BaT Lot #279,193, listed by Texas dealer CCM72 ($0 doc fee). Ends Wed Dec 16 at 12:19 PM AZ (11:19 AM PT). Dec 10 ~8:45 AM AZ: no bids yet, 484 watchers. Comps: BaT '72 C10 4x4 conversion $19,500 (10/23); BaT '72 K10 454/4-spd $25,250 (11/6); Hagerty '72 K10 350/4-spd $25,025 (11/25); BaT '70 K10 modified conversion $45,750 (11/20). Similar to tracked k10-312 ('71 conversion, $14,500 bid). Fair is about $15-22k given the conversion and repro VIN tag; over ~$25k would be pricey.",
  valueRating="fair"),
 dict(year=1983,make="Chevrolet",model="K10",trim="Silverado short-bed 4x4, frame-off custom, Gen V 5.3 LT / 6L80E (Barrett-Jackson Scottsdale 2027, No Reserve, newly docketed)",
  engine="Gen V LT 5.3L V8 (GM dealer-ordered), MSD Atomic AirForce intake",transmission="6L80E 6-speed automatic, 4WD",
  price=None,priceType="ask",auctionEnd=None,mileage=None,mileageNote="Not stated by Barrett-Jackson (classic.com lists TMU)",
  location="Scottsdale, AZ (Barrett-Jackson, WestWorld)",state="AZ",lat=33.6386,lng=-111.8865,
  source="Barrett-Jackson (Scottsdale 2027, No Reserve)",url=B+"1983-chevrolet-k10-silverado-pickup-306274",
  imageUrls=[f"{CDN}306274/{n}.jpg" for n in ("Front_3-4_Web","Rear_3-4_Web","Interior_Web")],
  condition=["frame-off restoration (per BJ)","LT 5.3 swap + 6L80E","new suspension lift, dual steering stabilizers","KMC 20x10 beadlocks, 35x14.50R20 M/T","steel cowl-induction hood","new chrome grille and deluxe bumper","TMI deluxe interior, Dakota Digital gauges","Vintage Air A/C","power windows/locks, RetroSound radio","power disc brakes"],
  redFlags="Auction lot, not a buy-now ad: crosses the block at Barrett-Jackson Scottsdale, Jan 23-31, 2027 (day/lot number not posted yet). No Reserve, no estimate; add the buyer's premium. Restomod, not original: engine/trans swapped (VIN 1GCEK14H0DF341231, H = factory 305). No mileage, rust, or builder info.",
  notes="BJ lot ID 306274, status 'Available', newly docketed (not on yesterday's docket check; classic.com shows it on the BJ 2027 page). VIN 1GCEK14H0DF341231 (K = 4WD). Comps: BJ 2026 '83 K10 Custom long bed 5.3 LS 4in lift sold $33,000; BJ 2026 lot 147.1 '85 K10 350/T400 6in lift $35,200; BJ Jan 2025 '87 K10 Silverado TBI lifted $42,900. A frame-off LT/6L80E short bed with Vintage Air and TMI interior should run higher, about $38-55k with premium, so it may finish at or over the cap. Local (WestWorld), so you can inspect it.",
  valueRating="fair"),
]
upd=[
 dict(url="https://bringatrailer.com/listing/1986-chevrolet-k10-pickup-33/",price=27750,
  notes="ENDED Wed Dec 9 at 1:42 PM AZ: BID TO $27,750 (5 bids, 537 watchers), reserve not met, NOT SOLD. Not a comp."),
 dict(url="https://bringatrailer.com/listing/1979-chevrolet-k10-pickup-24/",price=7500,
  notes="BaT lot #278,460, chassis CKL149F387136 (K = 4WD), No Reserve. Dec 10 ~8:45 AM AZ: bid still $7,500, 798 watchers. ENDS TODAY Thu Dec 10 at 1:20 PM AZ. Likely hammer about $15-25k; BaT '77 K10 sold $28,500 (11/29). Evening run: record the hammer with --sold."),
 dict(url="https://bringatrailer.com/listing/1977-chevrolet-k10-pickup-21/",price=17000,
  notes="Dec 10 AM: bid unchanged at $17,000, 819 watchers. Has a reserve. Ends Fri Dec 11 11:47 AM AZ."),
 dict(url="https://bringatrailer.com/listing/1971-chevrolet-k10-pickup-29/",price=14500,
  notes="BaT lot #278,911 (Mississippi dealer, No Reserve). Bid rose $13,500 -> $14,500 (Dec 10 ~8:45 AM AZ, 787 watchers). Ends Mon Dec 14 at 12:23 PM AZ. Comps: BaT '72 C10 4x4 conversion $19,500 (10/23); BaT '72 K10 454 4-spd $25,250 (11/6); BaT '70 K10 modified $45,750 (11/20). Expect roughly $15-22k given the VIN/conversion question."),
 dict(url="https://bringatrailer.com/listing/1984-chevrolet-k20-pickup-12/",price=18500,
  notes="BaT lot ends Tue Dec 15 at 2:03 PM AZ (1:03 PM PT). Dec 10 ~8:45 AM AZ: bid unchanged at $18,500, 535 watchers; has a reserve. Same truck (VIN 1GCGK24J6EJ144953) sold BJ Scottsdale Jan 2023 (~$39k) and BaT Mar 28 2023 for $37,250. A fair 2026 price is about $22-30k; a buy under ~$25k would be good for a sorted diesel Camper Special."),
]
json.dump(dict(listings=new+upd,comps=[]),open('../new_dec10_exec.json','w'),indent=2)
print(len(new),len(upd),len(bat70))
