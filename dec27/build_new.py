
import json
L = json.load(open('/workspace/k10-dashboard/listings.json'))
by = {l['id']: l for l in L['listings']}
e = json.load(open('/workspace/k10-dashboard/dec27/exec_candidates.json'))
b = json.load(open('/workspace/k10-dashboard/dec27/browser_candidates.json'))

def clean_exec(x):
    y = {k: v for k, v in x.items() if k not in ('firstSeen', 'relistOf', 'conditionNotes', 'take', 'id')}
    parts = []
    if x.get('notes'): parts.append(x['notes'].strip())
    cn = (x.get('conditionNotes') or '').strip()
    if cn and cn not in (x.get('notes') or ''):
        parts.append(cn)
    if x.get('take'):
        parts.append('Take: ' + x['take'].strip())
    y['notes'] = ' '.join(parts)
    if y.get('valueRating') == 'good':
        y['valueRating'] = 'great'
    if 'barrett-jackson' in y['url']:
        y['source'] = 'Barrett-Jackson (Scottsdale 2027)'
        y['priceType'] = 'bid'
    return y

listings = [clean_exec(x) for x in e['newFinds']]

fb = next(x for x in b['newFinds'] if '1176105471837078' in x['url'])
listings.append({
    'year': 1984, 'make': 'GMC', 'model': 'K1500', 'trim': 'Sierra regular cab short bed 4x4',
    'engine': '350 V8', 'transmission': 'Automatic', 'price': 39500, 'priceType': 'ask', 'auctionEnd': None,
    'mileage': 71000, 'mileageNote': fb['mileageNote'],
    'location': 'Reseda, CA', 'state': 'CA', 'lat': 34.2011, 'lng': -118.5365,
    'source': 'Facebook Marketplace', 'url': fb['url'],
    'imageUrls': fb['photos'][:15],
    'condition': ['350 V8', 'automatic', '4x4', 'seller says excellent condition'],
    'redFlags': "Very thin description; no title status, rust info, or VIN. 71,000 on a 5-digit-era odometer is unverified. $39,500 is a high ask for a stock '84 GMC K1500 unless the condition is exceptional.",
    'notes': "Seller: '1984 gmc sierra 350 motor 4x4 automatic excellent condition must see'. Has a short video. Seller highly rated (32 ratings). Ask $39,500.",
    'valueRating': 'pricey',
})

mc = next(x for x in b['newFinds'] if '1186748' in x['url'])
listings.append({
    'year': 1978, 'make': 'GMC', 'model': 'K1500', 'trim': 'Sierra 4x4 pickup',
    'engine': '350 CI V8', 'transmission': 'Automatic', 'price': None, 'priceType': 'bid',
    'auctionEnd': '2027-01-07T23:59:00-07:00',
    'mileage': None, 'mileageNote': mc['mileageNote'],
    'location': 'Kissimmee, FL (Mecum auction)', 'state': 'FL', 'lat': 28.292, 'lng': -81.4076,
    'source': 'Mecum Auctions (Kissimmee 2027)', 'url': mc['url'],
    'imageUrls': (mc.get('photos') or [])[:15],
    'condition': ['Lot E37', 'black over red', 'lift kit', 'wood bed', 'Chevy Rally wheels'],
    'redFlags': 'No bid shown yet. Crosses the block Thu Jan 7, 2027; time not posted. Title type listed as Registration. Mileage not listed (Classic.com: TMU).',
    'notes': "Mecum Kissimmee 2027 Lot E37. VIN TKL148F736051. Black over red, PS/PB, finished wood bed, lift kit, Chevy Rally wheels. No bid yet.",
    'valueRating': 'fair',
})

def note(i, extra):
    old = (by[i].get('notes') or '').strip()
    return (old + ' ' + extra).strip()

updates = [
    {'url': by['k10-138']['url'], 'price': 38989, 'notes': note('k10-138', 'Dec 27: Hemmings price cut $40,995 -> $38,989.')},
    {'url': by['k10-322']['url'], 'price': 29900, 'notes': note('k10-322', 'Dec 27: eBay classified now $29,900, down from $30,900.')},
    {'url': by['k10-381']['url'], 'price': 15000, 'notes': note('k10-381', 'Dec 27: Classic.com shows $15,000, down from $20,000 (relisted today via Wild About Cars Garage).')},
    {'url': by['k10-374']['url'], 'price': 34000, 'notes': note('k10-374', 'Dec 27: Facebook ask cut from $47,000 to $34,000.')},
    {'url': by['k10-371']['url'], 'price': 30000, 'notes': note('k10-371', 'Dec 27: Facebook ask raised from $28,500 to $30,000.')},
    {'url': by['k10-226']['url'], 'price': 30000, 'notes': note('k10-226', 'Dec 27: Classic.com shows $30,000, down from $32,000 (browser check).')},
    {'url': by['k10-267']['url'], 'price': 26000, 'notes': note('k10-267', 'Dec 27: Classic.com shows $26,000, down from $29,500 (browser check). Still above the ~$18-24k fair range.')},
    {'url': by['k10-319']['url'], 'notes': note('k10-319', 'Dec 27: Facebook marks this listing Pending at the $44,900 ask. Still listed; not treated as sold.')},
]
# Van Nuys already $28,000
assert by['k10-37']['price'] == 28000

batch = {'listings': listings + updates}
json.dump(batch, open('/workspace/k10-dashboard/new.json', 'w'), indent=2, ensure_ascii=False)
print('new listings', len(listings), 'updates', len(updates))
for x in listings:
    print(' NEW', x['year'], x['make'], x['model'], x.get('price'), x['priceType'], x.get('auctionEnd'), x.get('valueRating'), len(x.get('imageUrls') or []), x['url'])
for x in updates:
    print(' UPD', x.get('price'), x['url'])
