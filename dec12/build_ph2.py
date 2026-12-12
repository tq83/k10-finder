import json,re,copy
B=json.load(open('dec12/new_dec12_exec.phase1_backup.json'))
D=json.load(open('listings.json'))
byid={l['id']:l for l in D['listings']}
R={r['slug'].split('/')[0]:r for r in json.load(open('dec12/ccdnew/trucks.json'))}
def imgs(stock):
    t=open(f'dec12/ccdnew/pg_{stock}.html',errors='ignore').read()
    out=[]
    for u in re.findall(r'cdn\.dealeraccelerate\.com/classiccardeals/[^"\' ]+/1920x1440/[^"\' ]+',t):
        u='https://'+u.rstrip('\\')
        if u not in out: out.append(u)
    return out[:15]
KEEP=['year','make','model','trim','engine','transmission','price','priceType','auctionEnd','mileage','mileageNote','location','state','lat','lng','source','condition','redFlags','notes','valueRating','city','title','valueReason']
add=[]
# 1) WWV flip
add.append(dict(year=1972,make="GMC",model="K1500",trim="1500 4x4, orange, factory A/C, PTO winch (dealer flip of the Mecum KC truck)",
 title="1972 GMC K1500 4x4, factory A/C, PTO winch",city="Denver",
 engine="350 V8 (newer)",transmission="Automatic, 4WD",price=39900,priceType="ask",auctionEnd=None,
 mileage=None,mileageNote="92,519 shown; Mecum listed it as 92,516 TMU, so total is unknown",
 location="Denver, CO",state="CO",lat=39.7392,lng=-104.9903,source="Worldwide Vintage Autos",
 url="https://www.worldwidevintageautos.com/vehicles/22693/1972-gmc-1500",
 imageUrls=["https://cdn.dealeraccelerate.com/worldwide/1/11158/698075/1920x1440/w/1972-gmc-1500"],
 condition=["factory A/C","PTO winch","newer paint","power steering and brakes","orange with black/plaid interior","32in tires / lift (per Mecum)"],
 redFlags="Flip: same VIN (TKE142S504762) hammered at Mecum Kansas City Dec 4 2026 for $31,900; now asking $39,900 (~$8k over). Odometer TMU. Engine is a newer 350, not original.",
 notes="WWV stock MHM4417, VIN TKE142S504762. Asking $39,900 (est. $613/mo). Sold at Mecum Kansas City Dec 4 2026 for $31,900 (classic.com); WWV is reselling it about $8k over that hammer. Offer near the Mecum number.",
 valueRating="pricey",valueReason="$39,900 is about $8k over this exact truck's $31,900 Mecum KC sale 8 days earlier."))
# 2) k10-109 update
add.append(dict(url="https://www.facebook.com/marketplace/item/1634620551771204/",price=30000,priceType="ask",
 imageUrls=[
"https://scontent-iad6-1.xx.fbcdn.net/v/t39.30808-6/825271111_122328722630212445_6204418481113727570_n.jpg?stp=dst-jpg_tt6&cstp=mx2048x1536&ctp=s960x960&_nc_cat=105&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=946e27&_nc_ohc=5OZQ3BFdF4wQ7kNvwGsaxSl&_nc_oc=AdpDO-dgvpAWP5tI9f2O9MWL_7ySKKyNKQV2Jy2_NOr6lduASnFDLcOEL8uHdQCijXgdi2CqH_kxDmjwhdpT4DBS&_nc_zt=23&_nc_ht=scontent-iad6-1.xx&_nc_gid=KYXKxJh3mQ2gPvhvfypEJg&_nc_ss=7b3a8&oh=00_AQWVTXX1mNlhjdbeUcD3vqJe3_4k8Sr2QNYRh44FbDSb8Q&oe=6B232DCD",
"https://scontent-iad3-1.xx.fbcdn.net/v/t39.30808-6/825271101_122328722678212445_6562741399047811929_n.jpg?stp=dst-jpg_tt6&cstp=mx2048x1536&ctp=s960x960&_nc_cat=105&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=946e27&_nc_ohc=OUY5n5Z7mFEQ7kNvwHOHM3n&_nc_oc=AdorRR4rFApMq4v8F4qnQa3TE0zs9Soh4A5OZW7AIkUaUU-IwVzZgqUKsN3P3Exz6v-4utpTuBkJYQTA3Lk3B_eA&_nc_zt=23&_nc_ht=scontent-iad3-1.xx&_nc_gid=KYXKxJh3mQ2gPvhvfypEJg&_nc_ss=7b3a8&oh=00_AQUtsmDBlWjWhBnMNFTkfQoUe3F7i0P6DU9SxQhUz1MLVQ&oe=6B2339AC",
"https://scontent-iad3-1.xx.fbcdn.net/v/t39.30808-6/825327638_122328722702212445_2877876781395515837_n.jpg?stp=dst-jpg_tt6&cstp=mx2048x1536&ctp=s960x960&_nc_cat=107&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=946e27&_nc_ohc=MKLT0GltefQQ7kNvwH2Lg0h&_nc_oc=Adod2MkH3HeDxv0wK_bL9-gGeV5K3iJFeeDBSVPppMdEQa4iGJu-X3Ts-SuzrtRkA2r24Bo8WqTDArgTKPVARLL3&_nc_zt=23&_nc_ht=scontent-iad3-1.xx&_nc_gid=KYXKxJh3mQ2gPvhvfypEJg&_nc_ss=7b3a8&oh=00_AQVYUm1jaTZ1r9cvOCIqxd8oD3uUBNwXYRJ9jAHGPnDguw&oe=6B232511"],
 transmission="4L65E automatic (with 6.0 LS swap)",
 mileageNote="Listed as 11,111, which looks like a placeholder (likely swap-engine miles or filler)",
 notes="Dec 12: still active at $30k OBO in Holtville, CA; listed about 10 weeks. 6.0 LS / 4L65E swap, 11,111 mi shown (implausible). White/black, A/C, 2 owners, clean title. Seller account joined 2024 (10 ratings). No VIN; 'many extras' not specified."))
# 3) CCD re-points
REPOINT={'k10-21':'ams49308','k10-45':'ams49187','k10-52':'jjb4618','k10-100':'cbl02407','k10-203':'ams49016','k10-239':'cbl02399','k10-250':'ams49609','k10-289':'cbl02058'}
removes=[]
for oid,st in REPOINT.items():
    o=byid[oid]; n={k:copy.deepcopy(o[k]) for k in KEEP if k in o}
    n['url']='https://www.classiccardeals.com/vehicles/'+R[st]['slug']
    im=imgs(st); n['imageUrls']=im if im else o.get('imageUrls',[])
    n['notes']=(o.get('notes') or '')+f" Dec 12: Classic Car Deals moved to a new site; this truck is now stock {st.upper()} at the new URL (was {oid}, old /Listing/ URL retired), same price {R[st]['price']}."
    add.append(n); removes.append(o['url'])
# 4) CCD relists (live, previously reported via cross-posts, not currently tracked)
def ccd(st,**kw):
    r=R[st]; d=dict(price=int(r['price'].strip('$').replace(',','')),priceType="ask",auctionEnd=None,source="Classic Car Deals (consignment)",
      url='https://www.classiccardeals.com/vehicles/'+r['slug'],imageUrls=imgs(st)); d.update(kw); return d
add.append(ccd('cbl02505',year=1985,make="Chevrolet",model="K10",trim="Scottsdale short bed 4x4, 6.2 diesel, blue/silver",title="1985 Chevrolet K10 short bed 4x4, 6.2 diesel",
  engine="6.2L diesel V8",transmission="Automatic, 4WD",mileage=72989,mileageNote="72,989 shown",location="Texas (consignor's home)",city=None,state="TX",lat=31.0,lng=-99.0,
  condition=["A/C","power windows and locks","bedliner","new 31x10.5 tires","Sony stereo","short bed"],
  redFlags="6.2 non-turbo diesel is slow; check injection pump/glow plugs. Consignment broker (truck at owner's home in TX). Previously cross-listed by a TX dealer at $28,900 (k10-233, removed Nov 27).",
  notes="CCD stock CBL02505 (was old Listing 432378). Relist/still live: this truck was tracked as k10-233 (TX dealer, $28,900, removed Nov 27); the CCD consignment copy is still up at $34,900. Not a brand-new find.",
  valueRating="fair",valueReason="$34,900 is fair-to-high for a clean stock 6.2 diesel K10; it was $28,900 at the TX dealer."))
add.append(ccd('ams49615',year=1976,make="Chevrolet",model="K20",trim="Camper Special 3/4-ton 4x4, green",title="1976 Chevrolet K20 Camper Special 4x4",
  engine="V8 (not specified)",transmission="TH350 automatic (rebuilt), 4WD",mileage=None,mileageNote="77,777 shown, looks like a placeholder",location="California (consignor's home)",city=None,state="CA",lat=36.78,lng=-119.42,
  condition=["new moldings","rechromed bumper","fresh paint","new upholstery","rebuilt TH350"],
  redFlags="3/4-ton, not a K10. Placeholder mileage. Was $18,500 on Craigslist (k10-210, removed Dec 5); CCD asks $8,995 more.",
  notes="CCD stock AMS49615 (was old Listing 432457). Relist/still live: same truck as k10-210 (Craigslist LA/San Diego $18,500, removed Dec 5). Not a brand-new find.",
  valueRating="pricey",valueReason="$27,495 vs the same truck's $18,500 private ask last month."))
add.append(ccd('ams49439',year=1967,make="Chevrolet",model="K10",trim="Short bed 4x4, small rear window, blue",title="1967 Chevrolet K10 short bed 4x4, built 350, M21 4-speed",
  engine="Built 350 V8 (mild cam, 175 psi all cylinders)",transmission="Muncie M21 4-speed manual, NP203, 4.10 gears",mileage=None,mileageNote="Shown as 0; not given",location="California (consignor's home)",city=None,state="CA",lat=36.78,lng=-119.42,
  condition=["fresh blue paint","new seat and dash pad","locking hubs","disc brakes","upgraded wheels/tires","clean title","body/paint rated 8/10"],
  redFlags="Was tracked as k10-11 (CCD 431398, $27,000) and removed Nov 29 because ClassicCars.com showed it sold; CCD still shows it for sale at $27,000. Confirm it is actually available. No mileage.",
  notes="CCD stock AMS49439. Relist/still live: same $27,000 '67 K10 as removed k10-11. Not a brand-new find.",
  valueRating="fair",valueReason="$27k is fair for a first-year short-bed K10 4x4 with a 4-speed; comps for nicer '67 K10s run $35-48k."))
B['listings']+=add
B.setdefault('comps',[]).append(dict(year=1972,trim="GMC K1500 4x4 short bed, orange, newer 350/auto, factory A/C, PTO winch (Mecum Kansas City)",soldPrice=31900,soldDate="2026-12-04",
  mileage=None,mileageNote="92,516 shown, TMU",source="Mecum Kansas City 2026 (via classic.com)",url="https://www.classic.com/a/mecum-kansas-city-2026-knXgmM4/lots/1972-gmc-k1500-p6bzJgp"))
json.dump(B,open('new_dec12_exec.json','w'),indent=1)
open('dec12/repoint_removes.txt','w').write('\n'.join(removes)+'\n')
print(len(B['listings']),'listings in batch;',len(removes),'re-points')
for a in add[2:]: print(a['url'],len(a['imageUrls']))
