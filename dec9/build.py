import json
B="https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/"
CDN="https://barrettjacksoncdn.azureedge.net/staging/carlist/items/fullsize/cars/"
def imgs(i,e="jpeg"): return [f"{CDN}{i}/{n}.{e}" for n in ("Front_3-4_Web","Rear_3-4_Web","Interior_Web","Engine_Web")]
AUC="Auction lot, not a buy-now ad: crosses the block at Barrett-Jackson Scottsdale, Jan 23-31, 2027 (day/lot number not posted yet). No Reserve, no estimate; add the buyer's premium."
def bj(slug,i,year,model,trim,engine,trans,cond,flags,notes,mnote="Not stated by Barrett-Jackson (classic.com lists TMU)"):
    return dict(year=year,make="Chevrolet",model=model,trim=trim,engine=engine,transmission=trans,price=None,priceType="ask",auctionEnd=None,
      mileage=None,mileageNote=mnote,location="Scottsdale, AZ (Barrett-Jackson, WestWorld)",state="AZ",lat=33.6386,lng=-111.8865,
      source="Barrett-Jackson (Scottsdale 2027, No Reserve)",url=B+slug,imageUrls=imgs(i),condition=cond,redFlags=AUC+" "+flags,notes=notes,valueRating="fair")
bat84=["https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7046-scaled-90ae745577f58e9fd0bc62fb67e15518.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7020-scaled-2e6387f9abb399ff8729aa2e3f30f6c8.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7045-scaled-f0b5f0846473c9aa0f65f3709d74e5f7.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7044-scaled-d465fc99c8a0d46339df3f3108ce6e25.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7043-scaled-98d8f75b60f8047fd0077d71c04c5af9.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7042-scaled-04c047ff078f2dc9bd2c0d7f5ea9ef4b.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7041-scaled-86010e3de012567de967e156db7ce876.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7021-scaled-77a9e74eaaddc443f957648c2d35f89b.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7039-scaled-9c78c1e6cc3c03137811441817f33e13.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7037-scaled-6b3e718781aee03cef889257cf60ffa2.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7018-scaled-df4ef1e16fb7230d7981fe4485263cf2.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7036-scaled-2907a9e920d3d5f25f40ed652cfa507b.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7172-scaled-81dfa720f63c1400aaed3eb26cc26f75.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7170-scaled-e66073a2caece04cab93a8a9bee6840a.jpg", "https://bringatrailer.com/wp-content/uploads/2026/12/IMG_7049-scaled-66a59a072456b0fa5a321b777ad3bd8f.jpg"]
new=[
 dict(year=1969,make="GMC",model="K10 (3/4-ton axles)",trim="Short-box Stepside 4x4, red, lifted on 40in tires (Worldwide Vintage Autos, consignment dealer)",
  engine="350 V8",transmission="Automatic, 4WD",price=25900,priceType="ask",auctionEnd=None,mileage=None,
  mileageNote="eBay field shows 5,849, a 5-digit odometer on a 1969 truck; not actual miles",
  location="Denver, CO",state="CO",lat=39.7742,lng=-104.9398,source="eBay Motors classified (Worldwide Vintage Autos, stock WWVA1976.JF)",
  url="https://www.ebay.com/itm/920229173542",imageUrls=["https://i.ebayimg.com/images/g/2BAAAeSw3v1rFv0-/s-l1600.jpg"],
  condition=["red paint, a few chips and imperfections","short-box stepside","lifted, 40in tires on alloy wheels","3/4-ton axles","front disc brakes","PS/PB","clean title"],
  redFlags="VIN listed as 'OR95143', which is not a GM-format 1969 VIN (should read like KE14.../TE14...), so it is probably a state-assigned (Oregon?) number: the truck's origin as a factory K10 can't be confirmed, and the 3/4-ton axles suggest a swap or conversion. Odometer is meaningless. Heavy lift on 40s, so steering/driveline wear and highway manners need a test drive. Dealer consignment; eBay listing has no description text, only the headline.",
  notes="Listed Dec 7 on eBay at $25,900 (classified, no bidding). On WWV's own list since ~Dec 3 as 'Call For Price' (WWVA1976.JF); this is the first posted price. Comps: WWV sold '69 K10 stepside 4x4 AZ truck ask $24,900 (CTP3331) and '69 K10 350/4-spd ask $25,900 (MHM856); BaT '72 K10 454/4-spd $25,250 (11/6); BaT '72 C10 4x4 conversion $19,500 (10/23). Fair money if the title and VIN check out; offer lower given the non-GM VIN.",
  valueRating="fair"),
 bj("1985-chevrolet-k10-custom-pickup-305985",305985,1985,"K10","Custom Deluxe long-bed 4x4, silver/blue two-tone, lifted (highly original sheet metal)",
  "Small-block V8 (VIN code H = factory 305)","Automatic, 4WD",
  ["all original sheet metal (per BJ)","original engine-bay paint","lifted","chrome American Racing wheels","new mud-terrain tires","new exhaust","reupholstered bench","bed liner","PS/PB"],
  "VIN 1GCEK14H5FJ161341: 8th digit H = 5.0L 305 V8 from the factory (BJ only says 'small-block'). No mileage, rust, or A/C info.",
  "BJ lot ID 305985, status 'Available', newly docketed (not on yesterday's docket check). Closest-to-original of today's BJ adds. Comps: BJ 2026 lot 147.1 '85 K10 350/T400 6in lift sold $35,200; BJ Jan 2025 '87 K10 Silverado TBI 4in lift $42,900; BaT '87 V10 Custom Deluxe No Reserve $10,000 (11/18). Likely ~$25-38k hammer plus premium."),
 bj("1985-chevrolet-k10-custom-pickup-305608",305608,1985,"K10","Custom short-bed 4x4, Ruby Red repaint, 20in wheels / 35in tires",
  "350ci V8 (per BJ; VIN code H = factory 305)","3-speed automatic, 4WD",
  ["new custom Ruby Red paint","20in black wheels, 35x12.50R20 tires","custom seat, matching door panels, maroon carpet","short bed"],
  "AutoCheck shows accidents reported 10/18/1998 and 08/06/2001. VIN 1GCEK14H7FF358756 has engine code H (305), yet BJ says 350, so the engine is likely a replacement. Thin description: no lift spec, mileage, or rust info.",
  "BJ lot ID 305608, status 'Available'. Street-style build on 20s. Comps: BJ 2026 '85 K10 350/T400 6in lift $35,200; BJ 2026 '83 K10 5.3 LS 4in lift $33,000. Two accident records should hold it to ~$22-32k."),
 dict(year=1984,make="Chevrolet",model="K20 (3/4-ton)",trim="Silverado Camper Special + Sequoia pkg 4x4, two-tone Light Blue/Midnight Blue (BaT, private, reserve)",
  engine="6.2L diesel V8",transmission="3-speed automatic, dual-range transfer case",price=18500,priceType="bid",auctionEnd="2026-12-15T14:03:00-07:00",
  mileage=None,mileageNote="Odometer shows 58k (5-digit); Carfax notes a potential rollover (July 2014), total mileage unknown",
  location="Fox Island, WA",state="WA",lat=47.2515,lng=-122.6290,source="Bring a Trailer (private party, Montana title)",
  url="https://bringatrailer.com/listing/1984-chevrolet-k20-pickup-12/",imageUrls=bat84,
  condition=["refurbished before 2023","repainted factory two-tone ~4 years ago","blue interior refreshed","suspension lift, Rough Country shocks","Warn manual hubs","dual tanks","A/C, cruise, power windows/locks","17in alloys","fluids changed (engine, trans, t-case)"],
  redFlags="3/4-ton, not a K10. Has a reserve. TMU (Carfax rollover flag). 6.2 diesel is slow and parts are getting scarce; budget glow plugs/injection pump. Montana title held in owner's name, sold on behalf of parents.",
  notes="BaT lot ends Tue Dec 15 at 2:03 PM AZ (1:03 PM PT). Dec 9 ~8:30 AM AZ: bid $18,500 (4 bids), 369 watchers. Same truck (VIN 1GCGK24J6EJ144953) sold BJ Scottsdale Jan 2023 (~$39k) and BaT Mar 28 2023 for $37,250. A fair 2026 price is about $22-30k; a buy under ~$25k would be good for a sorted diesel Camper Special.",
  valueRating="fair"),
]
upd=[
 dict(url="https://bringatrailer.com/listing/1986-chevrolet-k10-pickup-33/",price=25000,auctionEnd="2026-12-09T13:42:00-07:00",
  notes="Dec 9 ~8:30 AM AZ: bid still $25,000 (3 bids, 538 watchers, 3,373 views). Has a reserve. Ends TODAY Wed Dec 9 at 1:42 PM AZ (12:42 PM PT). Phase 2 / evening run: record the hammer or 'bid to' for --sold."),
 dict(url="https://bringatrailer.com/listing/1979-chevrolet-k10-pickup-24/",price=7500,
  notes="BaT lot #278,460, chassis CKL149F387136 (K = 4WD). Bid rose $7,000 -> $7,500 (Dec 9 AM, 6 bids, 735 watchers). Ends Thu Dec 10 at 1:20 PM AZ. Likely hammer about $15-25k; BaT '77 K10 sold $28,500 (11/29)."),
 dict(url="https://bringatrailer.com/listing/1977-chevrolet-k10-pickup-21/",price=17000,
  notes="Dec 9 AM: bid unchanged at $17,000 (12 bids, 789 watchers). Ends Fri Dec 11 11:47 AM AZ."),
 dict(url="https://bringatrailer.com/listing/1971-chevrolet-k10-pickup-29/",price=13500,
  notes="BaT lot #278,911 (Mississippi dealer, No Reserve). Bid rose $9,500 -> $13,500 (Dec 9 ~8:30 AM AZ, 11 bids, 724 watchers). Ends Mon Dec 14 at 12:23 PM AZ. Comps: BaT '72 C10 4x4 conversion $19,500 (10/23); BaT '72 K10 454 4-spd $25,250 (11/6); BaT '70 K10 modified $45,750 (11/20). Expect roughly $15-22k given the VIN/conversion question."),
 dict(url="https://www.classic.com/veh/1973-gmc-k1500-sierra-grande-tky143f716312-nXOD574/",price=32000,
  notes="VIN TKY143F716312 (GMC 4WD half-ton, 1973). Dec 9: the Hagerty Marketplace copy (now slug '1973-GMC-Sierra-1500', same listing id 9965bb94..., Drive The Coast, Santa Rosa Beach FL) shows status LISTED at $32,000, down from $34,000; Hagerty shows 8,808 on the odometer, 350 / 3-speed auto, dark blue. CLASSIC.COM has shown 'Pending Sale' since Nov 29, so availability is unclear; confirm before acting. CCD cross-post (stock AMS49601) was $38,999. Buy direct from Drive The Coast."),
]
json.dump(dict(listings=new+upd,comps=[]),open('../new_dec9_exec.json','w'),indent=2)
print(len(new),len(upd))
