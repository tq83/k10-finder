import json
p='/workspace/k10-dashboard/listings.json'
d=json.load(open(p))
for l in d['listings']:
    u=l.get('url','')
    if 'pGrz0gW' in u:
        l['notes']=(l.get('notes') or '')+' Dec 31: same truck also posted on Facebook Marketplace (Phoenix) at the same $34,895, 96,228 mi, clean title, original paint: https://www.facebook.com/marketplace/item/1507119030791014/'
    if 'bw4575' in u.lower() or '2GCEK14HXG1189924' in (l.get('notes') or ''):
        l['notes']=(l.get('notes') or '')+' Dec 31: re-posted on eBay as item 147750651877 (https://www.ebay.com/itm/147750651877), still $34,900.'
        print('patched GR', u)
json.dump(d,open(p,'w'),indent=2)
