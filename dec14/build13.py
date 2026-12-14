import json,re,html
def gal(f):
    s=open(f,errors='ignore').read()
    m=re.search(r'data-gallery-items=(["\'])(.*?)\1',s,re.S)
    return [x['large']['url'].split('?')[0] for x in json.loads(html.unescape(m.group(2)))][:15]
d=json.load(open('../listings.json'))
L={l['id']:l for l in d['listings']}
def upd(id,**kw):
    o=L[id]; x=dict(url=o['url'],**kw)
    if 'notes_add' in x: x['notes']=(o.get('notes') or '').rstrip()+' '+x.pop('notes_add')
    return x
new=[
 dict(year=1984,make="Chevrolet",model="K10",trim="Scottsdale short-bed 4x4, Midnight Blue, 350 crate swap, lifted on 33s (BaT, private party, No Reserve)",
  engine="GM Goodwrench 350ci crate V8 (installed 2023), electric-choke carb, HEI, dual exhaust w/ DynoMax mufflers",
  transmission="4-speed automatic, NP208 dual-range transfer case, Warn manual locking hubs",
  price=5000,priceType="bid",auctionEnd="2026-12-20T11:10:00-07:00",
  mileage=None,mileageNote="46k shown on 5-digit odometer; Carfax flags a January 2001 mileage inconsistency after six-digit entries from 1996 (TMU)",
  location="Grand Blanc, MI",state="MI",lat=42.9275,lng=-83.6300,source="Bring a Trailer (private party, AutoAppraise, No Reserve)",
  url="https://bringatrailer.com/listing/1984-chevrolet-k10-pickup-25/",imageUrls=gal('bat_1984-chevrolet-k10-pickup-25.html'),
  condition=["factory K10 4x4 (VIN 1GCEK14H...)","Scottsdale trim, 6.5ft Fleetside short bed","350 crate V8 swap (2023)","refreshed frame, suspension, brakes; rebuilt axles; new fuel tank (seller)","lift kit, 33x12.50 BFG KO on 15in Rally wheels","factory Midnight Blue, oxidized paint","rust damage pictured","blue cloth bench, A/C, tilt, sliding rear window","accident-free Carfax","clean Michigan title"],
  redFlags="Rust damage and oxidized paint are pictured in BaT's close-ups (Michigan truck that started in Florida), so study the gallery for cab corners, rockers and bed. Carfax shows a mileage inconsistency (TMU). Non-original engine (2023 crate 350). Removed trim pieces come loose with the sale.",
  notes="BaT Lot #279,899, chassis 1GCEK14H7EF343608. Listed Dec 13; bid $5,000, 87 watchers at ~8:30 AM AZ. Ends Sun Dec 20 at 11:10 AM AZ. No Reserve. One registered owner in Florida, then 19 years with the seller's family (son did the refurbishment). Comps: BaT '84 K10 Silverado $29,500 (10/2); BaT '84 GMC K1500 High Sierra $18,000 (7/2); Hagerty '84 K10 Custom Deluxe 4-spd $14,980 (10/14); BaT '79 K10 refurbished No Reserve $13,500 (12/11) and $18,000 (11/19); BaT '77 K10 lifted $28,500 (11/29). With visible rust and a non-original motor, about $15-22k is fair; over ~$25k would be pricey.",
  valueRating="fair"),
]
updates=[
 upd('k10-312',price=21000,notes="Dec 13 ~8:30 AM AZ: bid rose $16,500 -> $21,000 (987 watchers, No Reserve). Ends Mon Dec 14 12:23 PM AZ. Already past the $15-22k estimate given the C10 cab on a K10 frame; above ~$22k is getting pricey."),
 upd('k10-276',price=19000,notes_add="Dec 13: PRICE DROP $21,000 -> $19,000 OBO (ad updated Sat Dec 12 10:50 PM AZ; ad now shows Woodland Park, CO, same post id 8007573450). Seller: 350/4-speed, 163k 'original miles' (odometer rolled over), 2nd owner, garage kept, no major rust, original window sticker/brochure/sales order, clean CO title. At $19k OBO it's a good buy if the rust claim holds.",valueRating="great"),
 upd('k10-146',price=48995,notes_add="Dec 13: price drop $49,995 -> $48,995 (same on davisautosales.com and davis4x4.com)."),
 upd('k10-345',notes_add="Dec 13: CCD re-posted it on ClassicCars.com as CC-2138434 (new ID, same $19,900, 150,000 listed, stock CBL02058)."),
]
json.dump({"listings":new+updates,"comps":[]},open('../new_dec13_exec.json','w'),indent=1)
print(len(new),len(updates),[len(n['imageUrls']) for n in new])
