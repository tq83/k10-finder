import json,re
ex=json.load(open('new_dec4_exec.json')); w=json.load(open('new_dec4_watch.json'))
L=list(ex['listings'])
for l in L:
    if l['url'].endswith('2134143'):
        l['notes']+=" Cross-post check Dec 4: eBay 147711108899 ($39,900, Walled Lake MI) is NOT this truck. The eBay ad shows Blue/White, 124 mi, seller 'GR Auto Gallery of Detroit Commerce Twp' (VIN field zeros), which matches k10-31. This gray truck's only other listing found is GR's own site at $39,900."
L.append({"url":"https://classiccars.com/listings/view/2115341",
 "notes":"GR Auto Gallery (Metro Detroit store). Blue/white two-tone, 4in lift, aluminum radiator, chrome bumpers. Price raised 11/1 from $45,900 to $46,110 on ClassicCars.com (Hemmings shows $46,110 too). 11/4/26: price cut to $40,110 on ClassicCars.com ($6,000 drop); GR Auto Gallery's own site (stock BW4575) and Fourbie Exchange now show $39,900. Dec 4: also cross-posted on eBay https://www.ebay.com/itm/147711108899 at $39,900 or Best Offer ($500 deposit), Walled Lake MI, Blue/White, 124 mi (matches by color, mileage and store; eBay VIN field is zeros). GR's eBay feedback includes two recent buyer complaints (title/VIN mismatch on a CJ, odometer swap on a '79 K-10), so verify VIN and title before any deposit."})
L.append({"url":"https://www.classic.com/veh/1985-chevrolet-k10-customdeluxe-short-bed-pickup-1-nO7GXEn/","price":23900,
 "notes":"Listed Oct 21. Classic.com showed $26,110; a search snippet showed $25,900 on GR's own site, which blocks fetches (403). Dec 4: price DROP to $23,900 on eBay https://www.ebay.com/itm/147713482652 (VIN match, 1GCEK14H1FS195464), down from $26,110. A short bed 4x4 at this price is in the low part of the band."})
L.append({"url":"https://www.classic.com/veh/1981-chevrolet-k10-short-bed-pickup-1gcek14h2bf350-pgwYVOp/","price":26900,
 "notes":"VIN 1GCEK14H2BF350140. GR's own pages are blocked (403); seen on Classic.com. Dec 1: same truck also on Hemmings as https://www.hemmings.com/classifieds/listing/1981-chevrolet-k10-grand-rapids-mi-2956895 at $28,900 (no change). Dec 4: price DROP to $26,900 on eBay https://www.ebay.com/itm/147706122583 (was $28,900); same city, mileage and color, but that eBay ad shows no VIN, so the match is likely, not confirmed."})
L+=w['listings']
h=open('dec4/ss5387.html').read(); ss=[]
for u in re.findall(r'https://cdn\.dealeraccelerate\.com/streetside/6/53579/\d+/1920x1440/(?:w/)?1978-gmc-k-15-4x4-z77',h):
    if u not in ss: ss.append(u)
L.append({"year":1978,"make":"GMC","model":"K15","trim":"Sierra Grande 4x4 short bed (Z77 package), Dark Bright Blue Metallic",
 "engine":"350 V8","transmission":"700R4 4-speed automatic (overdrive swap), 4WD; 10-bolt front, 12-bolt rear 3.07",
 "price":45495,"priceType":"ask","auctionEnd":None,"mileage":None,"mileageNote":"2,761 shown; dealer marks it 'Unknown' (TMU)",
 "location":"Mesa, AZ (Streetside Classics Phoenix showroom)","state":"AZ","lat":33.3906,"lng":-111.8203,
 "source":"Streetside Classics (dealer)","url":"https://www.streetsideclassics.com/vehicles/5387-phx/1978-gmc-k-15-4x4-z77",
 "imageUrls":ss[:15],
 "condition":["short bed","350 V8, 700R4 overdrive","15in rally wheels, 31x10.50R15 Mickey Thompson tires","upgraded gauges","new blue custom cloth interior","power steering, tilt, power front discs","receipts and owner's manual","dealer, 101 photos"],
 "redFlags":"'New Arrival, details coming soon': no rust, frame, title or paint history yet. Mileage unknown (TMU). 700R4 is a swap (not original). Price includes Streetside's doc fee; Streetside asks retail-plus. It's in AZ, so an in-person look is easy (614 E Auto Center Dr, Mesa; 480-926-1344).",
 "notes":"Stock 5387-PHX, VIN TKR1481548414 (K = 4WD, 1/2-ton). Also on Classic.com (dated Dec 3). Dec 4 page check: the description is still only the one-line spec list plus 'New Arrival! Details coming soon'; nothing on rust or title. Fair for a clean 350/auto short-bed driver is about $30-38k (BaT '77 K10 sold $28,500 11/29; BaT refurbished '73 K20 sold $49,000 12/3), so this is high unless the full write-up shows a fresh restoration.",
 "valueRating":"pricey"})
k=open('dec4/browser_k15_detail.txt').read()
fb=re.findall(r'https://scontent\S+',k)
assert len(fb)==6, len(fb)
L.append({"year":1982,"make":"Chevrolet","model":"K10","trim":"Silverado 4x4 (seller lists it as 'K15'), red/red",
 "engine":"Small-block 400 V8 per seller (likely swapped; not the factory engine for an '82)","transmission":"Automatic, 4WD",
 "price":21500,"priceType":"ask","auctionEnd":None,"mileage":120000,"mileageNote":"120,000 per seller; not documented",
 "location":"Wickenburg, AZ (approximate per Facebook)","state":"AZ","lat":33.9686,"lng":-112.7296,
 "source":"Facebook Marketplace (private)","url":"https://www.facebook.com/marketplace/item/3065491263790689/",
 "imageUrls":fb[1:]+fb[:1],
 "condition":["dual tanks","clean title","2 owners","paid off","'runs and drives amazing' per seller","private seller"],
 "redFlags":"Brand-new seller account (joined Facebook in 2026): scam check (see it in person, match title to VIN, no deposits). Rust not mentioned. SB400 per seller isn't factory-correct for an '82 (likely swapped), so verify the engine. Chevy didn't badge a 'K15'; confirm K10 by VIN.",
 "notes":"Listed Dec 3 (~20 hours before the Dec 4 morning check) by 'Northern Miller'. Seller text: 1982 Chevy Silverado 4x4, small-block 400, automatic, 120k miles, dual tanks, 'original RPM tech', 'excellent condition', clean title, $21,500. Red exterior, red interior. Facebook shows 'no significant damage or problems'. About an hour from Phoenix; near the bottom of the budget, so worth a quick look if it checks out.",
 "valueRating":"great"})
mi=[x.strip() for x in open('dec4/mecum1185725_imgs.txt') if x.strip()]
L.append({"year":1983,"make":"Chevrolet","model":"K10","trim":"Silverado 4x4, red over tan (Mecum Kissimmee lot K112)",
 "engine":"V8 (size not stated), Mickey Thompson valve covers, dual exhaust","transmission":"Automatic, 4WD",
 "price":None,"priceType":"ask","auctionEnd":None,"mileage":None,"mileageNote":"Not shown on the Mecum page",
 "location":"Kissimmee, FL (Mecum auction)","state":"FL","lat":28.292,"lng":-81.4076,
 "source":"Mecum Auctions (Kissimmee 2027)","url":"https://www.mecum.com/lots/1185725/1983-chevrolet-k10-silverado-pickup/",
 "imageUrls":mi,
 "condition":["factory-style A/C","power windows and locks","power steering and brakes","rally wheels","bed rails, sliding rear window","auction"],
 "redFlags":"Auction lot, not a buy-now ad: crosses the block Sat Jan 9, 2027 (Kissimmee, Lot K112); Mecum doesn't post a time per lot. No estimate or bid shown. Mileage not stated. Add Mecum's buyer's premium (~10%) and transport from Florida.",
 "notes":"VIN 2GCEK14H7D1166483 (K = 4WD, H = 305 V8 code). Red/tan, tan interior, 80 photos incl. undercarriage. Highlights: V-8, automatic, 4WD, A/C, power windows/locks, rally wheels, AM/FM, window rain guards.",
 "valueRating":"fair"})
json.dump({"listings":L,"comps":ex['comps']},open('new_dec4_combined.json','w'),indent=1)
print(len(L),'listings',len(ex['comps']),'comps')
