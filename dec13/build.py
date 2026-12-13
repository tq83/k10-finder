import json,re,html
def gal(f):
    s=open(f,errors='ignore').read()
    m=re.search(r'data-gallery-items=(["\'])(.*?)\1',s,re.S)
    return [x['large']['url'].split('?')[0] for x in json.loads(html.unescape(m.group(2)))][:15]
def fb(slug,n=15):
    return [f"https://www.fourbieexchange.com/storage/uploads/{slug}-{i}.jpg" for i in range(1,n+1)]
CDN="https://barrettjacksoncdn.azureedge.net/staging/carlist/items/fullsize/cars/306200/"
new=[
 dict(year=1987,make="Chevrolet",model="V10 (K10)",trim="Silverado Fleetside 4x4, 4-speed, white over Saddle Tan (BaT, dealer, reserve)",
  engine="5.7L (350) V8, factory 210 hp",transmission="4-speed manual, dual-range transfer case, manual locking hubs",
  price=20255,priceType="bid",auctionEnd="2026-12-18T13:59:00-07:00",
  mileage=None,mileageNote="18k shown on 5-digit odometer (about 1,500 added by the dealer); total unknown (TMU). Oklahoma title marked odometer 'Exempt'",
  location="Stigler, OK",state="OK",lat=35.2537,lng=-95.1230,source="Bring a Trailer (dealer twtrucksequipment, reserve)",
  url="https://bringatrailer.com/listing/1987-chevrolet-c-k-v10-pickup-44/",imageUrls=gal('bat_1987-chevrolet-c-k-v10-pickup-44.html'),
  condition=["factory 4x4 V10 (VIN 1GCEV14K...)","350 V8 + 4-speed manual","recent white repaint","spray-on bed liner","Saddle Tan cloth bench","factory A/C, cassette","dual fuel tanks","15in Rally wheels, new 31in General Grabber X3 (Nov 2026)","clean Carfax (no accidents)","Nevada history"],
  redFlags="Total mileage unknown (TMU); OK title carries a 'Classic' brand and an 'Exempt' odometer notation. Recent repaint (ask what was under it). Voltage gauge not always accurate. Has a reserve; $0 doc fee.",
  notes="BaT Lot #279,708, chassis 1GCEV14K7HJ142893 (V = 4WD). Dec 12 ~8:30 AM AZ: bid $20,255, 513 watchers. Ends Fri Dec 18 at 1:59 PM AZ. Comps: BaT '87 V10 Silverado SB 2.5in lift $46,000 (11/28, No Reserve); BaT '87 V10 Custom Deluxe 4-spd $10,000 (11/18, Canadian-market); BaT '87 GMC V1500 Sierra Classic $29,524 (8/12); BJ '87 V10 Silverado lifted $42,900 (1/2025). A stock repainted Silverado 4-speed long bed is fair at about $22-30k; over ~$32k would be pricey.",
  valueRating="fair"),
 dict(year=1971,make="Chevrolet",model="K20 (VIN reads half-ton series)",trim="Pickup 4x4, 6.0L Vortec swap, blue/white, lifted on 37s (BaT, dealer, reserve)",
  engine="6.0L Vortec V8 (installed 2026), Summit fabricated intake, '317' heads, stainless headers, dual exhaust",transmission="4L80E 4-speed automatic, dual-range transfer case",
  price=11000,priceType="bid",auctionEnd="2026-12-18T11:42:00-07:00",
  mileage=None,mileageNote="180 shown on replacement Dakota Digital gauges (~108 since the swap); total unknown (TMU)",
  location="Lomira, WI",state="WI",lat=43.5914,lng=-88.4437,source="Bring a Trailer (dealer cschaefer16, reserve)",
  url="https://bringatrailer.com/listing/1971-chevrolet-k20-pickup-9/",imageUrls=gal('bat_1971-chevrolet-k20-pickup-9.html'),
  condition=["factory K (4WD) VIN","LS 6.0 swap + 4L80E (2026)","suspension lift, dual stabilizers","hydroboost 4-wheel discs","17in Mickey Thompson wheels, 37x12.5 Baja Legends","blue/white repaint","spray-in bed liner","Dakota Digital gauges","bench seat, floor shifter","bubbling in passenger door jamb (pictured)"],
  redFlags="Chassis KE141Z645896: under the usual 1967-72 Chevy truck VIN decode the '14' series means half-ton (K10), but BaT lists it as a K20. Ask what axles/springs it has. Visible bubbling in the lower passenger door jamb, so check for rust. Fresh 2026 swap with ~108 miles on it. Wisconsin title. Has a reserve.",
  notes="BaT Lot #279,611. Dec 12 ~8:30 AM AZ: bid $11,000, 544 watchers. Ends Fri Dec 18 at 11:42 AM AZ. Comps: BaT '73 K20 refurbished lifted $49,000 (12/3); BaT '72 K10 454/4-spd $25,250 (11/6); BaT '70 K10 modified 355/700R4 lifted $45,750 (11/20); BaT '71 K10 modified, k10-312, is at $16,500 bid. A fair price for a fresh LS-swapped lifted '71 with a VIN/series question and some rust is about $20-30k.",
  valueRating="fair"),
 dict(year=1970,make="GMC",model="K2500 (3/4-ton)",trim="4x4, 396 big block, original White/Medium Blue, 2in lift (Dover Speed Shop via Fourbie Exchange)",
  engine="396ci V8",transmission="Original TH400 3-speed automatic, 4x4",
  price=34900,priceType="ask",auctionEnd=None,
  mileage=None,mileageNote="4,633 shown (TMU) per the listing",
  location="Stow, MA",state="MA",lat=42.4370,lng=-71.5056,source="Fourbie Exchange (dealer: Dover Speed Shop)",
  url="https://www.fourbieexchange.com/listing/1970-gmc-k2500-44-34-ton",imageUrls=fb("9229/1970-gmc-k2500-44-34-ton"),
  condition=["factory 3/4-ton 4x4 (per listing)","396 big block + original TH400","Oregon-life truck, 'rust-free' per seller","solid original floors/frame/cab corners (seller)","original White/Medium Blue colors","black vinyl bench","PS, PB, push-button radio, HD springs","2in Rough Country lift, factory steel wheels","new Kenda Klever A/T2 tires","clean Oregon title"],
  redFlags="Dealer listing; VIN 'upon request', so 4x4/series and the 396 aren't verified yet. Mileage TMU. Seller-reported condition only; East Coast dealer (shipping from MA). 3/4-ton ride.",
  notes="Fourbie Exchange listing (new Dec 12), seller Dover Speed Shop, Stow MA. Comps: BaT '73 K20 refurbished lifted $49,000 (12/3); BaT '78 K20 Scottsdale 4in lift $24,000 (10/30); Hagerty '70 K20 350/4-spd asks $33,995 (k10-176) and '72 K20 asks $39,500 OBO (k10-177). A rust-free original-color big-block K2500 is fair in the low-mid $30s; $34,900 is fair, with room to negotiate.",
  valueRating="fair"),
 dict(year=1975,make="Chevrolet",model="K20 (3/4-ton)",trim="Scottsdale 4x4, one owner, original Moss Gold/white paint, 350/4-speed (Dover Speed Shop; Fourbie + ClassicCars)",
  engine="Original 350ci V8",transmission="Original 4-speed manual, 4x4",
  price=28900,priceType="ask",auctionEnd=None,
  mileage=33388,mileageNote="33,388 'original miles' per the seller (one owner); ClassicCars.com copy lists odometer 0. Not documented in the ad",
  location="Stow, MA",state="MA",lat=42.4370,lng=-71.5056,source="Fourbie Exchange (dealer: Dover Speed Shop; also ClassicCars.com CC-2136434)",
  url="https://www.fourbieexchange.com/listing/1975-chevrolet-k20-scottsdale-4x4",imageUrls=fb("9228/1975-chevrolet-k20-scottsdale-4x4"),
  condition=["one owner from new (seller)","original paint and metal (seller)","original 350 + 4-speed","Southern California life, no salt","solid floors/frame/cab corners/bed (seller)","factory A/C (blows cold), PS, power discs","Scottsdale trim, Delco AM/FM","original brown cloth bench","factory steel wheels, new Power King tires","original California title from new"],
  redFlags="Seller claims only (one owner, 33k original miles): ask for the CA title, records, and VIN (VIN 'upon request'). ClassicCars.com copy shows odometer 0 and $28,500 vs $28,900 on Fourbie. East Coast dealer (shipping from MA). 3/4-ton, long bed, stock height.",
  notes="Cross-posted: ClassicCars.com CC-2136434 (Holliston, MA, Dover Speed Shop) shows $28,500 in the details while its description says $28,900, so the asking price is $28.5-28.9k. Comps: BaT '78 K20 Scottsdale 4in lift $24,000 (10/30); BaT '85 K20 Scottsdale $17,155 (11/5); BaT '86 K20 ZZ4 $21,750 (11/3); BaT '76 K10 Scottsdale $23,500 (10/21). The one-owner original-paint low-mile story supports a premium: fair is about $24-30k if the claims check out.",
  valueRating="fair"),
 dict(year=1987,make="GMC",model="V1500 (K1500)",trim="Short bed 4x4, LS3 swap, 12in lift on 40s, two-tone (Barrett-Jackson Scottsdale 2027, No Reserve, newly docketed)",
  engine="Rebuilt fuel-injected LS3 V8 (from a 2012 Camaro)",transmission="700R4 4-speed automatic w/ 3,600-rpm FTI converter; rebuilt 1-ton axles, 5.13 gears, lockers",
  price=None,priceType="ask",auctionEnd=None,
  mileage=None,mileageNote="Not stated by Barrett-Jackson (classic.com lists TMU)",
  location="Scottsdale, AZ (Barrett-Jackson, WestWorld)",state="AZ",lat=33.6386,lng=-111.8865,
  source="Barrett-Jackson (Scottsdale 2027, No Reserve)",url="https://www.barrett-jackson.com/2027-scottsdale/docket/vehicle/1987-gmc-v1500-custom-pickup-306200",
  imageUrls=[CDN+"Front_3-4_Web.jpeg",CDN+"Interior_Web.jpeg",CDN+"Engine_Web.jpeg"],
  condition=["factory V (4WD) VIN 1GTEV14K9HF713481","LS3 swap + 700R4 OD","rebuilt 1-ton axles, 5.13s, lockers","12in spring lift, high steer","22in Fuel wheels, 40in Toyo M/T","two-tone paint, bed toolbox","black buckets + console","amp/sub audio"],
  redFlags="Auction lot, not a buy-now ad: crosses the block at Barrett-Jackson Scottsdale, Jan 23-31, 2027 (day/lot number not posted yet). No Reserve, no estimate; add the buyer's premium. Heavily modified show/mud build (12in lift, 40s on 22s, 5.13 gears): not a stock square body, poor highway manners likely. No mileage, rust, or builder info.",
  notes="BJ lot ID 306200, status 'Available', No Reserve (found on classic.com's BJ 2027 page, GMC query; not in prior docket checks). Comps: BJ Jan 2025 '87 K10 Silverado TBI 4in lift $42,900; BJ 2026 '85 K10 350 6in lift $35,200; BJ 2026 '86 GMC K1500 body-off $66,000. Expect roughly $35-55k with premium; big-lift builds are hit-or-miss at BJ. Local (WestWorld), so you can inspect it.",
  valueRating="fair"),
]
upd=[
 dict(url="https://bringatrailer.com/listing/1977-chevrolet-k10-pickup-21/",price=32500,
  notes="SOLD on BaT for $32,500 on Fri Dec 11 (GriotsMotors to MEA720, 939 watchers). Ended about 11:47 AM AZ. Use --sold."),
 dict(url="https://www.ebay.com/itm/880178172017",
  notes="ENDED Fri Dec 11 at 10:25 AM AZ with 0 bids at the $39,990 opening (BIN $49,990), NOT SOLD. eBay says the seller (vacarguys2, Henrico VA) relisted it or one like it; the new item number wasn't shown (browser pass). VIN 1GTCC14H4FF705156 is a C (2WD) VIN although the ad says 4WD. Not a comp."),
 dict(url="https://bringatrailer.com/listing/1971-chevrolet-k10-pickup-29/",price=16500,
  notes="Dec 12 ~8:30 AM AZ: bid rose $15,000 -> $16,500 (916 watchers, No Reserve). Ends Mon Dec 14 12:23 PM AZ. Expect about $15-22k given the C10 cab on a K10 frame."),
 dict(url="https://bringatrailer.com/listing/1984-chevrolet-k20-pickup-12/",price=20000,
  notes="Dec 12 ~8:30 AM AZ: bid rose $18,500 -> $20,000 (591 watchers, reserve). Ends Tue Dec 15 2:03 PM AZ. Same truck sold BaT 3/2023 $37,250. Fair 2026 price about $22-30k."),
 dict(url="https://bringatrailer.com/listing/1970-chevrolet-k10-pickup-29/",price=12345,
  notes="Dec 12 ~8:30 AM AZ: bid unchanged at $12,345 (577 watchers, reserve). Ends Wed Dec 16 12:19 PM AZ. Born 2WD (CE VIN on a repro tag). Fair about $15-22k."),
]
for l in new: assert l['imageUrls'], l['url']
json.dump(dict(listings=new+upd,comps=[]),open('../new_dec12_exec.json','w'),indent=2)
print(len(new),len(upd))
