import json,re,copy
B='/workspace/k10-dashboard/'
d=json.load(open(B+'new_dec9_exec.json'))
db=json.load(open(B+'listings.json'))
byid={L['id']:L for L in db['listings']}
txt=open(B+'browser_dedupe_dec9.txt').read().splitlines()
fb=[]
for ln in txt[16:24]:
    m=re.search(r'(https://scontent\S+)',ln); fb.append(m.group(1))
fb[7]=fb[7].split('&oh=')[0]+'&oh=00_AQU-gi3h28aa_IisKACYNzmBL5rntiiY4WdsVg-_qDb1Pw&oe=6B1F5B4A'
assert len(fb)==8
new=[]
new.append(dict(year=1984,make="Chevrolet",model="K10",trim="Silverado short bed 4x4 'Sequoia Special', white (claimed rust-free survivor)",
  engine="Small-block V8 (displacement not stated)",transmission="TH350 automatic",price=44900,priceType="ask",auctionEnd=None,
  mileage=64586,mileageNote="64,586 claimed original (seller); not documented",location="Las Vegas, NV",state="NV",lat=36.1716,lng=-115.1391,
  source="Facebook Marketplace (private, seller account joined 2024)",url="https://www.facebook.com/marketplace/item/1154407720847715/",
  imageUrls=fb,condition=["claimed survivor 'showroom condition'","3 owners","short bed","lived in SW Wyoming / S Utah, never salted (seller)","clean title (seller)","Used - Good"],
  redFlags="4x4 only stated in the title; the description never mentions it, so check for a transfer case/front axle in the photos or in person. 'Original miles' isn't documented. Seller's FB account is new (2024). Facebook location is approximate. 'Sequoia Special' is a dealer/regional trim name; ask for the SPID (glovebox) sticker.",
  notes="Listed ~12h before the Dec 9 morning browser pass. Price is high for a stock 305/350 driver unless it's a true low-mile survivor: BaT '84 K10 Silverado 4x4 sold $29,500 (10/2/26); BaT '87 V10 Silverado SB (No Reserve, repaint) $46,000 (11/28/26); BaT '86 GMC K1500 Sierra Classic $32,500 (8/31/26). A documented 64k-mile rust-free Silverado could justify the high $30s to ~$40k; $44,900 is an opening ask. Las Vegas is ~5 hr from Phoenix.",
  valueRating="pricey"))
new.append(dict(year=1987,make="Chevrolet",model="V10 (K10)",trim="Custom Deluxe short bed 4x4, white over blue",
  engine="V8 (seller says 350/5.7; VIN engine code H = factory 305)",transmission="Manual",price=500,priceType="bid",
  auctionEnd="2026-12-15T17:40:00-07:00",mileage=84369,mileageNote="84,369 shown (5-digit odometer, not stated as actual)",
  location="Portland, OR",state="OR",lat=45.5152,lng=-122.6784,source="eBay Motors auction (private seller babyjordan007)",
  url="https://www.ebay.com/itm/840204365468",imageUrls=["https://i.ebayimg.com/images/g/YfYAAeSw61FrDh3w/s-l1600.jpg"],
  condition=["clean title (eBay)","4WD (eBay drive type)","manual transmission","short box","seller posts 123 photos"],
  redFlags="RESERVE NOT MET at $500 (1 bid), so the real price is unknown. AutoCheck score 44 (below the 55-72 range for similar trucks), 5 owners, title check 'Minor Issue'. VIN 1GCEV14H3HS145708 has engine code H (305), but the listing says 350, so the engine is a swap or the listing is wrong. End time approximate: page said 'Ends in 6d 9h' at ~8:40 AM AZ Dec 9.",
  notes="Auction ends about Tue Dec 15, ~5:40-6:40 PM AZ (extended bidding: bids in the last minute add 60 s). Seller has 100% feedback, 136 items sold, mostly trucks. Comps for a plain Custom Deluxe 4x4: BaT '87 V10 Custom Deluxe 4-spd (No Reserve) $10,000 (11/18/26); BaT '84 GMC K1500 High Sierra $18,000 (7/2/26); BaT '85 K1500 Sierra Classic $17,000 (11/16/26). Fair is ~$12-20k; watch where the reserve sits.",
  valueRating="fair"))
new.append(dict(year=1984,make="Chevrolet",model="K10",trim="Long bed 4x4, black over brown (modified)",
  engine="305ci V8 (VIN code H)",transmission="Automatic",price=26900,priceType="ask",auctionEnd=None,
  mileage=None,mileageNote="36,524 shown, TMU (classic.com)",location="Mankato, MN",state="MN",lat=44.1636,lng=-93.9994,
  source="Unique Classic Cars (dealer), via Classic.com",url="https://www.classic.com/veh/1984-chevrolet-k10-long-bed-pickup-1gcek14h2ef3064-pJbwDgp/",
  imageUrls=["https://images.classic.com/vehicles/a56fce6eddc023693be8443a6809e288.jpg"],
  condition=["long bed","modified (classic.com)","automatic","verified dealer"],
  redFlags="Thin listing so far (posted Dec 9); no description, rust or lift details. Mileage is TMU. I couldn't find the dealer's own page (Unique's site search only turned up other '84 K10s). Minnesota truck: check cab corners, rockers, bed floor and frame for salt rust.",
  notes="VIN 1GCEK14H2EF306496 (K = 4WD, H = 305). Unique Classic Cars, 2015 Bassett Dr, Mankato MN. Long beds sell for less than short beds. Comps: BaT '84 K10 Silverado $29,500 (10/2/26); Hagerty '84 K10 Custom Deluxe 4-spd $14,980 (10/14/26); BJ '83 K10 long bed 5.3 LS lifted $33,000 (1/2026). Fair is ~$18-25k for a 305 long bed, so $26,900 is a bit high; room to negotiate.",
  valueRating="fair"))
# relist of k10-271
r=copy.deepcopy(byid['k10-271'])
for k in ('id','firstSeen'): r.pop(k,None)
r['url']="https://www.ebay.com/itm/227652936675"
r['imageUrls']=["https://i.ebayimg.com/images/g/DWMAAeSw-Mdqert8/s-l1600.jpg"]+[u for u in r.get('imageUrls',[]) if u.startswith('http')][:6]
r['imageUrl']=r['imageUrls'][0]
r['notes']=r.get('notes','')+" Dec 9 RELIST: eBay item 227652936675 (classified, $30,900, 108,315 mi, same VIN, AP Vintage Motors, Statesville NC). No price change. The previously tracked item 227630805683 ended Dec 1. Same truck as ClassicCars k10-60."
r['price']=30900
new.append(r)
def upd(i,extra):
    L=byid[i]; return dict(url=L['url'],notes=(L.get('notes') or '')+' '+extra)
new+= [
 upd('k10-64',"Dec 9: re-posted on eBay by the Orlando dealer (Clear Coast Motors) as item 900153365172 (https://www.ebay.com/itm/900153365172), $42,495 OBO (down $1,000 from the earlier $43,495 eBay ad), 37,249 mi; features list 4WD high/low (drive-type field wrongly says RWD)."),
 upd('k10-125',"Dec 9: eBay relist again as item 307325396677 (https://www.ebay.com/itm/307325396677), still $47,995 OBO, 34,584 mi, Richmond VA; no price change (earlier eBay copies 307300102868, 307313192971)."),
 upd('k10-29',"Dec 9: also on eBay as item 128240848856 (https://www.ebay.com/itm/128240848856), $16,500 OBO (no change): 454 4bbl, rebuilt 4-speed, 4in lift, new steering box/stabilizer, 39,726 mi shown, Medium Blue, VIN CKD1481191403 (K = 4WD)."),
 upd('k10-06',"Dec 9: also on eBay as item 147718974277 (https://www.ebay.com/itm/147718974277), $26,900 OBO (GR stock B6682 S, 67,175 mi), $210 under the ClassicCars ask."),
 upd('k10-285',"Dec 9: also on Hemmings (https://www.hemmings.com/classifieds/listing/1985-gmc-tea-sd-2981237, listed Dec 1, $33,995 per Hypercars); TMU (odometer 30,252, turned over), newer GM crate 350, lower body repainted last year. No price change."),
 upd('k10-292',"Dec 9: also on Hemmings as '1978 GMC 4X4 Z77', Mesa AZ (https://www.hemmings.com/classifieds/listing/1978-gmc-mesa-az-2981838); same Streetside photo; Hemmings price not shown."),
]
d['listings']+=new
json.dump(d,open(B+'new_dec9_combined.json','w'),indent=2)
print(len(d['listings']),len(d.get('comps',[])))
