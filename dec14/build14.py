import json
d=json.load(open('../listings.json'))
L={l['id']:l for l in d['listings']}
def upd(id,**kw):
    o=L[id]; x=dict(url=o['url'],**kw)
    if 'notes_add' in x: x['notes']=(o.get('notes') or '').rstrip()+' '+x.pop('notes_add')
    return x
cl_imgs=['https://images.craigslist.org/01313_9D7hUPD4M8D_0t20t2_600x450.jpg','https://images.craigslist.org/00F0F_5eLffNtdQWk_0t20t2_600x450.jpg','https://images.craigslist.org/00t0t_gA7aGhydhwb_0t20t2_600x450.jpg','https://images.craigslist.org/00F0F_jymcXNG6Stx_0t20t2_600x450.jpg','https://images.craigslist.org/00a0a_i8TxZZQpTZk_0gv0t2_600x450.jpg','https://images.craigslist.org/00n0n_6nx8TUXVF3G_0il0t2_600x450.jpg','https://images.craigslist.org/01212_haj1JSGtW0W_0t20t2_600x450.jpg','https://images.craigslist.org/00y0y_9s538VJg2TE_0t20t2_600x450.jpg']
new=[
 dict(year=1974,make="Chevrolet",model="K10",trim="Cheyenne short-bed 4x4, black, mild lift (Craigslist, private seller)",
  engine="350 V8",transmission="700R4 automatic (not the original 1974 transmission), 4WD",
  price=25000,priceType="ask",auctionEnd=None,
  mileage=90000,mileageNote="90,000 per seller / CL odometer field; 1974 truck with a 5-digit odometer, so unverified",
  location="Lamont (Bakersfield), CA",state="CA",lat=35.2485,lng=-118.9363,source="Craigslist (Bakersfield, by owner)",
  url="https://www.craigslist.org/view/d/lamont-1974-chevrolet-k10-cheyenne-4x4/5DycZTL9kwCnmY7h6RfXab",imageUrls=cl_imgs,
  condition=["private seller","350 V8 with a 700R4 automatic swap","factory K10 4x4 per ad (no VIN shown)","Cheyenne short bed fleetside","black paint (looks like a satin/flat respray in photos)","mild lift on aluminum slot wheels and mud tires","seller says straight, rust-free body","all-new Painless wiring harness","A/C with all-new parts (seller says it blows cold), power steering","blue bucket seats with console (likely from a later truck)","clean title in hand; currently on CA non-op registration","1974 = pre-smog in CA (no smog check to transfer)"],
  redFlags="Brand-new ad (posted Sun Dec 13, 1:55 PM AZ) with only 8 photos and no VIN, so 4x4 originality can't be checked yet. The 700R4 is a swap and the interior buckets/console look non-original. The paint looks like a satin/flat black respray, which can hide bodywork, so check cab corners, rockers, floors and bed despite the rust-free claim. 90k miles is unverifiable on a 5-digit odometer. The truck is on non-op registration, so the buyer pays CA back fees and registration. Seller wants cash or a cashier's check at their bank.",
  notes="Dec 14 new on Craigslist Bakersfield (post id 8015620113, posted Sun Dec 13 1:55 PM AZ). Asking $25,000 firm-sounding ('serious buyers only, no trades'). Comps: BaT '74 K10 Custom Deluxe $13,750 (11/6/26), BaT '73 K10 Cheyenne $27,000 (10/29/26), BaT '75 K10 $22,500 (9/22/26), BaT '75 K10 $35,250 (10/3/26), BaT '79 K10 refurbished $13,500 (12/11) and $18,000 (11/19), BaT '77 K10 lifted $28,500 (11/29). Tracked '75 K10 Silverado 4-speed (k10-276) asks $19,000 OBO. For a resprayed, rewired driver with a trans swap, fair is about $18-24k, so $25k is at the top of fair; offer below ask after an in-person look. About 5.5 hours' drive from Phoenix.",
  valueRating="fair"),
 dict(year=1972,make="GMC",model="K1500",trim="Long-bed fleetside 4x4, black, 4-speed, lifted on new wheels/tires (Worldwide Vintage Autos)",
  engine="V8 (size not stated)",transmission="4-speed manual, 4WD",
  price=38900,priceType="ask",auctionEnd=None,
  mileage=None,mileageNote="34,596 shown; sold mileage exempt (WWV: odometer reading only), so TMU",
  location="Denver, CO",state="CO",lat=39.7735,lng=-104.9420,source="Worldwide Vintage Autos (consignment dealer, stock CTP5816)",
  url="https://www.worldwidevintageautos.com/vehicles/22695/1972-gmc-k1500",
  imageUrls=["https://cdn.dealeraccelerate.com/worldwide/1/11159/698135/1920x1440/w/1972-gmc-k1500"],
  condition=["consignment dealer","'Rare K10 4x4' per dealer (GMC K1500)","V8, 4-speed manual","power steering, power brakes, front discs","black over black; not original color (dealer form says Body Color Original: No)","lifted, about $5k of new wheels and mud tires per dealer","cab clearance lights, chrome bumpers","a few paint chips/imperfections (dealer disclosure)","30-point inspection report in the photo set"],
  redFlags="Very thin description: engine size, title status and rust aren't stated, and WWV says it doesn't check frames, floors or suspension. It's a repaint (not original color). Mileage exempt. Only one photo could be pulled (the WWV page and photo gallery return 403 to curl; the page loaded through the web fetch tool). Earlier in the week the detail page returned 404 even though the truck was on the list, so call to confirm it's available. The Dec 12 browser pass read VIN TKE142B503878 (T = GMC, K = 4WD, E = V8, 1 = half-ton, 4 = pickup, 2 = '72, B = Baltimore); this run didn't confirm it.",
  notes="Dec 14 new: WWV detail page now loads (it 404'd on the Dec 12 browser follow-up), $38,900, 34,596 mi exempt, stock CTP5816. Comps: Mecum KC '72 GMC K1500 350/auto/A/C $31,900 (12/4/26), BaT '72 K10 454 4-speed $25,250 (11/6/26), Hagerty '72 K10 350/4-spd $25,025 (11/25/26), BaT '72 K10 $19,500 (10/23/26), BaT '73 K10 Cheyenne $27,000 (10/29/26). The same dealer's '72 GMC K1500 350/auto (k10-337) asks $39,900. Fair is about $27-33k for a lifted repainted 4-speed, so $38,900 is pricey unless an inspection shows a solid, rust-free truck.",
  valueRating="pricey"),
]
updates=[
 upd('k10-312',price=26500,notes="Dec 14 ~8:30 AM AZ: bid rose $21,000 -> $26,500 (1,037 watchers, No Reserve). Ends TODAY Mon Dec 14 12:23 PM AZ. Already past the $15-22k fair estimate for a C10 cab on a K10 frame, so it's pricey from here."),
 upd('k10-318',price=25000,notes_add="Dec 14 ~8:30 AM AZ: bid $20,000 -> $25,000 (622 watchers). Ends Tue Dec 15 2:03 PM AZ."),
 upd('k10-349',price=8000,notes_add="Dec 14 ~8:30 AM AZ: bid $5,000 -> $8,000 (389 watchers, No Reserve). Ends Sun Dec 20 11:10 AM AZ."),
]
json.dump({"listings":new+updates,"comps":[]},open('../new_dec14_exec.json','w'),indent=1)
print(len(new),len(updates))
