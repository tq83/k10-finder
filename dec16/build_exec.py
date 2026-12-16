import json
d=json.load(open('../listings.json'))
L={l['id']:l for l in d['listings']}
def upd(i,price=None,add=''):
    l=L[i]; o={'url':l['url']}
    if price is not None: o['price']=price; o['priceType']=l.get('priceType','bid')
    if add: o['notes']=(l.get('notes') or '').rstrip()+' '+add
    return o
B=[
 upd('k10-318',25750,"Dec 16 ~8:30 AM AZ: ENDED Tue Dec 15 2:03 PM AZ, BaT 'Bid to USD $25,750' (Lot #279,117), reserve NOT met, NOT SOLD. Not a comp; the merge moves it to removed (auction ended)."),
 upd('k10-320',15000,"Dec 16 ~8:30 AM AZ (eBay page via web fetch): ENDED Tue Dec 15 5:26 PM PST = 6:26 PM AZ at US $15,000 (30 bids), Reserve NOT met, NOT SOLD. eBay says 'The seller has relisted this item or one like this' (relist URL not found; the seller's items page was empty via web fetch). Watch the browser pass for the relist. Not a comp; the merge moves it to removed."),
 upd('k10-323',24444,"Dec 15 ~8:30 AM AZ: $12,345 -> $23,333. Dec 16 ~8:25 AM AZ: bid $24,444 (reserve, not No Reserve). Ends TODAY Wed Dec 16 12:19 PM AZ. Now above the ~$15-22k fair range for a 2WD-born conversion."),
 upd('k10-333',15000,"Dec 15: $11,250. Dec 16 ~8:25 AM AZ: bid $15,000 (reserve). Ends Fri Dec 18 11:42 AM AZ."),
]
json.dump({'listings':B,'comps':[]},open('../new_dec16_exec.json','w'),indent=1)
print(len(B))
