import json,copy
d=json.load(open('../listings.json'))
L={l['id']:l for l in d['listings']}
def upd(i,price=None,add=''):
    l=L[i]; o={'url':l['url']}
    if price is not None: o['price']=price; o['priceType']=l.get('priceType','bid')
    if add: o['notes']=(l.get('notes') or '').rstrip()+' '+add
    return o
B=[
 upd('k10-323',26250,"Dec 17 ~8:20 AM AZ: ENDED Wed Dec 16 12:19 PM AZ, BaT 'Bid to USD $26,250' (Lot #279,193), reserve NOT met, NOT SOLD (seller CCM72; post-auction offers possible). Not a comp; the merge moves it to removed (auction ended)."),
 upd('k10-333',22000,"Dec 17 ~8:20 AM AZ: bid $15,000 -> $22,000 (reserve). Ends Fri Dec 18 11:42 AM AZ. Now inside the ~$20-30k fair range."),
 upd('k10-349',9650,"Dec 17 ~8:20 AM AZ: bid $8,700 -> $9,650 (No Reserve). Ends Sun Dec 20 11:10 AM AZ."),
 upd('k10-332',None,"Dec 17 ~8:20 AM AZ: bid unchanged at $20,255 (reserve). Ends Fri Dec 18 1:59 PM AZ."),
 upd('k10-360',None,"Dec 17 ~8:50 AM AZ (eBay via web fetch): still $34,999 opening bid, 0 bids, reserve not met, 'Ends in 5d 10h' (about Tue Dec 22 ~7 PM AZ)."),
 upd('k10-121',39000,"Dec 17 ~8:25 AM AZ: PRICE DROP $49,000 -> $39,000 on Bird's site (detail page and list page both show $39,000; Bird cut several prices overnight). Now at the high end of fair for a 454/auto K15 with TMU miles; offer ~$32-35k."),
 upd('k10-126',34000,"Dec 17 ~8:25 AM AZ: PRICE DROP $39,000 -> $34,000 on Bird's site (detail and list pages). Comps: BaT '73 K10 Cheyenne $27,000 (10/29/26), BaT '72 K10 454/4-spd $25,250 (11/6/26)."),
 upd('k10-73',30950,"Dec 17 ~8:25 AM AZ: B&B sale price now $30,950 (list $34,500 less $3,600 'B & B Discount' plus $50 doc fee); was $31,600. Hemmings card also shows $30,950."),
]
old=L['k10-337']
r=copy.deepcopy(old)
for k in ('id','firstSeen','imageUrl'): r.pop(k,None)
r.update({
 'url':'https://classiccars.com/listings/view/2144991/1972-gmc-k1500-for-sale-in-denver-colorado-80216',
 'price':41900,'priceType':'ask','source':'ClassicCars.com (Worldwide Vintage Autos)',
 'imageUrls':['https://photos.classiccars.com/cc-temp/listing/214/4991/62820405-1972-gmc-k1500-std.jpg','https://cdn.dealeraccelerate.com/worldwide/1/11158/698075/1920x1440/w/1972-gmc-1500'],
 'trim':'1500 4x4, orange, factory A/C, PTO winch (WWV relist of k10-337; dealer flip of the Mecum KC truck)',
 'redFlags':"RELIST at a HIGHER price: same stock MHM4417 / VIN TKE142S504762 as k10-337 ($39,900), now $41,900. Hammered at Mecum Kansas City Dec 4 2026 for $31,900, so WWV is now asking ~$10k over that. Odometer TMU. Engine is a newer 350, not original. WWV says it doesn't check frames, floors or suspension.",
 'notes':"Dec 17 ~8:40 AM AZ: RELIST/PRICE INCREASE of k10-337. The old WWV page (vehicles/22693) now returns 404, but WWV's inventory list and this ClassicCars.com ad (CC-2144991, opened today) show the same truck: stock MHM4417, VIN TKE142S504762, orange over black/plaid, 350/auto, factory A/C, PTO winch, newer paint, 92,519 shown, Denver CO, $41,900 (was $39,900). Comps: Mecum KC same truck $31,900 (12/4/26); BaT '73 K10 Cheyenne $27,000 (10/29/26); Hagerty '72 K10 350/4-spd $25,025 (11/25/26). Fair is ~$30-34k; offer near the Mecum number.",
 'valueReason':"$41,900 is ~$10k over this exact truck's $31,900 Mecum KC sale on Dec 4.",
 'valueRating':'pricey'})
B.append(r)
arena=[f'https://classiccarsarena.com/storage/listings/18654/{i}.jpg' for i in range(14)]
B.append({
 'year':1986,'make':'Chevrolet','model':'K20','trim':'Custom Deluxe Stepside 4x4 (3/4-ton), one owner since new, Steel Gray Metallic (Hemmings, sold via WeBe Autos)',
 'title':'1986 Chevrolet K20 Custom Deluxe Stepside 4x4, one owner','city':'Patchogue',
 'engine':'Jasper 5.7L (350) V8 replacement long-block, ~2,800 mi since install',
 'transmission':'3-speed automatic (heavy-duty), 4.10 gears, locking hubs',
 'price':31995,'priceType':'ask','auctionEnd':None,
 'mileage':78764,'mileageNote':'78,764 claimed original miles (one owner, receipts and original documents per listing); engine is a replacement with ~2,800 mi',
 'location':'Patchogue, NY','state':'NY','lat':40.7657,'lng':-73.0151,
 'source':'Hemmings','url':'https://www.hemmings.com/listing/1986-chevrolet-k20-patchogue-ny-968767',
 'imageUrls':['https://thumbor78-auction-u.hmn.com/4641630/c242d460c8b2308c5fc6a88fde97c991.jpg']+arena,
 'condition':['one owner since new','78k original miles (claimed)','repainted ~2016 in original color','replacement Jasper 350','rear fenders and steps replaced (rust)','original frame (seller: very nice)','original bed wood','dash cracks'],
 'redFlags':"Rear fenders/steps were replaced because of rust (New York truck); check cab corners, rockers and floors. Replacement engine (Jasper long-block), so not numbers-matching. Factory fuel gauge and temp gauge don't work. 3/4-ton (K20), not a K10. Listed through WeBe Autos (Riverhead NY) for the owner; the same ad is on AutoRoundup and Classic Cars Arena, where the price was cut from $34,995 to $31,995.",
 'notes':"Dec 17 ~8:45 AM AZ: NEW. Hemmings K20 index shows it at $31,995 (listing page opened; detail text is JS-only), full ad text and photos from the Classic Cars Arena copy (asking $31,995, struck-through $34,995). VIN 1GCGK24M7GJ170314, WeBe stock LDI8625. Bought new at Ness & Jobe Chevrolet, Patchogue NY. Options: HD chassis, tow package, Stepside box with side rails, PS/PB, gauges. Original dual exhaust, new brakes/lines and tires ~1,000 mi ago. Comps: BaT '86 K20 Silverado ZZ4 $21,750 (11/3/26); BaT '85 K20 Scottsdale LB $17,155 (11/5/26); BaT '78 K20 Scottsdale lifted $24,000 (10/30/26); BaT '76 K10 Custom Deluxe Stepside $33,000 (10/1/26). Factory K20 Stepsides are scarce and the one-owner history is a plus, but fair is about $22-28k; $31,995 is high. Offer mid-$20s.",
 'valueRating':'pricey','valueReason':'About $4-10k over recent BaT K20 sales ($17-24k); the one-owner Stepside story earns some premium, not this much.'})
json.dump({'listings':B,'comps':[]},open('../new_dec17_exec.json','w'),indent=1)
print(len(B))
