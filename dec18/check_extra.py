import json, re, urllib.request

with open("/workspace/k10-dashboard/listings.json") as f:
    ldb = json.load(f)

print("=== BJ 2027 URLS IN listings.json ===")
bj = [l for l in ldb["listings"] if "barrett-jackson" in (l.get("url") or "").lower()]
print(f"Count: {len(bj)}")
for l in bj[:3]:
    print(" ", l["id"], l["year"], l["make"], l["model"], l["url"])

print("\n=== CHECK GR AUTO GALLERY IN listings.json ===")
for l in ldb["listings"] + ldb["removed"]:
    if "gr auto" in json.dumps(l).lower() or "grauto" in json.dumps(l).lower():
        if l.get("year") == 1985:
            print(" ", l.get("id"), l.get("year"), l.get("price"), l.get("url"))

print("\n=== CHECK CLASSIC CAR DEALS MATCHES BY PRICE/YEAR ===")
targets = [(1976, 21495), (1971, 19995), (1977, 45995), (1973, 38999), (1972, 35400), (1979, 19900)]
for yr, pr in targets:
    hits = [l for l in ldb["listings"] + ldb["removed"] if l.get("year") == yr and l.get("price") == pr]
    print(f"  {yr} ${pr}: {len(hits)} matches -> {[h.get('id') for h in hits]}")

print("\n=== CHECK B&B TRACKED TRUCKS LIVE STATUS ===")
bnb_tracked = [l for l in ldb["listings"] if "bnbautosales.com" in (l.get("url") or "")]
for l in bnb_tracked:
    try:
        req = urllib.request.Request(l["url"])
        with urllib.request.urlopen(req, timeout=15) as r:
            s = r.read().decode("utf-8", errors="ignore")
            sold = "SOLD" in s.upper() and ("THIS VEHICLE HAS BEEN SOLD" in s.upper() or "SOLD!" in s.upper())
            pm = re.search(r'Sale Price[^$]{0,60}\$([0-9,]+)', s, re.I) or re.search(r'\$([0-9]{2},[0-9]{3})', s)
            print(f"  {l['id']} ({l['year']} {l['make']} {l['model']} tracked=${l['price']}): HTTP {r.status}, price={pm.group(1) if pm else '?'}, sold_hint={sold}")
    except Exception as e:
        print(f"  {l['id']} ({l['url']}): ERR {e}")
