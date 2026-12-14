import json
B=json.load(open('dec14/new_dec14_exec.phase1.json'))
D=json.load(open('listings.json'))
byid={l['id']:l for l in D['listings']}
def upd(i,note,**kw):
    o=byid[i]; d=dict(url=o['url'],notes=(o.get('notes') or '').rstrip()+' '+note); d.update(kw); return d
# k10-350 cross-post note (in-batch new listing)
for l in B['listings']:
    if 'lamont-1974' in l['url']:
        l['notes']=l['notes'].rstrip()+(" Dec 14 cross-post: the same truck is on Facebook Marketplace (Bakersfield, CA) at the same $25,000, 90k mi, 350/700R, "
          "same seller wording (straight rust-free body, all-new Painless wiring, cold A/C, PS, clean title on non-op, cash or cashier's check): "
          "https://www.facebook.com/marketplace/item/1642257374368869/ . The Craigslist ad has 8 photos (FB copy had 4), so the CL photos are kept.")
add=[]
add.append(upd('k10-320',"Dec 14 ~8:45 AM AZ (eBay page via web fetch): bid $12,100 -> $12,300 (25 bids), reserve still NOT met, 56 watchers (browser). Page said 'Ends in 1d 9h'; browser pass showed 'Tuesday 06:26 PM', so the end is about Tue Dec 15 6:26 PM AZ (extended bidding). AutoCheck still 44, 5 owners, title check 'Minor Issue'.",
    price=12300,priceType="bid",auctionEnd="2026-12-15T18:26:00-07:00"))
add.append(upd('k10-105',"Dec 14: Exotic Car Trader also has it on eBay as a classified, https://www.ebay.com/itm/257892447358 , $39,999 (same VIN CKL149S163724, 6,000 mi, 383, gray/black), $1,500 under this carsforsale ask and $996 under the Hemmings copy (k10-138)."))
add.append(upd('k10-47',"Dec 14: eBay cross-post https://www.ebay.com/itm/377723272649 , '1975 GMC K15' $35,999 OBO, 892 mi (same truck, same price)."))
add.append(upd('k10-170',"Dec 14: GR relisted it on eBay under another new item id, https://www.ebay.com/itm/147725312179 (stock B6865 K), $29,900 OBO, 33,621 mi, 350/4-speed, white/blue."))
add.append(upd('k10-290',"Dec 14: GR cross-posted it on eBay, https://www.ebay.com/itm/147728770624 , $39,900 OBO ($210 under the ClassicCars/Hemmings $40,110), 66,605 mi, gray/black, Plainfield IN, '4WD Standard Cab LB'."))
add.append(upd('k10-29',"Dec 14: Classic Auto Mall also has it on eBay, https://www.ebay.com/itm/128249499259 , $16,500 OBO, 39,726 mi, 454/rebuilt 4-speed, 4in lift (same truck, same price)."))
# relist of removed k10-150
add.append(dict(year=1972,make="GMC",model="K2500",trim="3/4-ton 4x4, red-orange, 4-speed (Beverly Hills Car Club relist)",
 engine="V8 (not confirmed)",transmission="4-speed manual, 4WD",price=26500,priceType="ask",auctionEnd=None,
 mileage=None,mileageNote="Odometer listed as 0 (placeholder)",location="Los Angeles, CA",state="CA",lat=34.05,lng=-118.24,
 source="eBay Motors (Beverly Hills Car Club, dealer)",url="https://www.ebay.com/itm/227654782789",
 imageUrls=["https://i.ebayimg.com/images/g/nuAAAeSw8Z9qTPMn/s-l1600.webp","https://i.ebayimg.com/images/g/W30AAeSwmo9qTPMn/s-l1600.webp",
  "https://i.ebayimg.com/images/g/kNgAAeSwwz5qTPMn/s-l1600.webp","https://i.ebayimg.com/images/g/ZLkAAeSw6BhqTPMn/s-l1600.webp"],
 condition=["dealer","4-speed manual","3/4 ton","orange"],
 redFlags="3/4-ton K25/K2500, not a K10/K15. Mileage is a placeholder (0); title shown as 'unspecified'. Beverly Hills Car Club's eBay ads say almost nothing about condition, rust or engine, so get an inspection. $250 eBay deposit.",
 notes="RELIST, not a brand-new find: same truck as k10-150 (eBay 227583361691, $29,950, removed Nov 23 after that ad ended Oct 30); the main eBay photo is identical (nuAAAeSw8Z9qTPMn). Back on eBay as item 227654782789 at $26,500 OBO, $3,450 lower than before. Page (web fetch, Dec 14 ~8:45 AM AZ) shows 'Time left: 6h 18m' (the fixed-price ad cycles about 3 PM AZ today; BHCC ads usually renew), last revised Dec 13. Comps: Fourbie '70 GMC K2500 $34,900 ask (k10-334), Hagerty '70 K20 $33,995 / '72 K20 $39,500 OBO asks (k10-176/177), BaT '78 K20 Scottsdale lifted $24,000 (10/30), BaT '73 K20 refurbished $49,000 (12/3).",
 valueRating="fair",valueReason="$26,500 is fair-to-good for a '72 GMC 3/4-ton 4x4 4-speed if it's solid; the description is too thin to call it a deal."))
# Mecum L200 (seen Dec 1, held as 4x4-unconfirmed; browser now reads VIN 2GCEK14H...)
add.append(dict(year=1983,make="Chevrolet",model="K10",trim="Pickup 4x4, maroon/black, restored with 540 big-block (Mecum Kissimmee lot L200)",
 engine="540 CI V8 (Dart block, Pro TopLine aluminum heads, Edelbrock intake, Holley carb, MSD)",transmission="4L80E 4-speed automatic (standalone controller, Hughes converter), 4WD",
 price=None,priceType="ask",auctionEnd=None,mileage=None,mileageNote="Not shown",
 location="Kissimmee, FL (Mecum auction)",state="FL",lat=28.292,lng=-81.4076,source="Mecum Auctions (Kissimmee 2027)",
 url="https://www.mecum.com/lots/1184853/1983-chevrolet-k10-pickup/",
 imageUrls=["https://res.cloudinary.com/mecum/image/upload/v1793185204/auctions/FL27/1184853/166357.jpg"],
 condition=["auction","restomod","nut-and-bolt restoration (Mecum)","4in Rough Country lift, 35in Mickey Thompsons","rebuilt axles, 4.10 gears","Corbeau seats, AutoMeter gauges","bed-mounted fuel cell"],
 redFlags="Auction lot, not a buy-now ad: crosses the block Sun Jan 10, 2027 (Kissimmee, Lot L200); no estimate or bid shown. Big-block restomod, so it may bid past $50k. Bed fuel cell (check legality/registration in AZ). Add the buyer's premium and transport from Florida. VIN only partly read (2GCEK14H..., K = 4WD) by the browser pass; the Mecum page via web fetch shows no VIN.",
 notes="Dec 14: first seen Dec 1 but held back because 4x4 wasn't confirmed; today's browser pass read the VIN as 2GCEK14H... (5th character K = 4WD, Canadian-built 2G), so it's now tracked like k10-297. Mecum highlights: comprehensive nut-and-bolt restoration, ceramic-coated 3in Flowmaster exhaust, color-matched undercarriage, March pulleys, BedRug and tonneau, ARP stainless hardware. Comp: same-auction big-block K1500 restomod k10-297 (ZZ502, no estimate).",
 valueRating="fair",valueReason="No estimate yet; a restored 540 big-block K10 will likely hammer around $40-60k, at or above the top of the range."))
B['listings']+=add
json.dump(B,open('new_dec14_exec.json','w'),indent=1)
print(len(B['listings']))
