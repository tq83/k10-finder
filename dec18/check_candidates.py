import re, json, os

with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen_raw = [line.strip() for line in f if line.strip()]
seen = set(re.sub(r'^https?://(www\.)?', '', u.rstrip('/').lower()) for u in seen_raw)

with open("/workspace/k10-dashboard/listings.json") as f:
    ldb = json.load(f)

all_l = ldb.get("listings", []) + ldb.get("removed", [])

def search_ldb(kw):
    hits = []
    for l in ldb.get("listings", []):
        if kw.lower() in json.dumps(l).lower():
            hits.append(("ACTIVE", l.get("id"), l.get("year"), l.get("make"), l.get("model"), l.get("price"), l.get("url")))
    for l in ldb.get("removed", []):
        if kw.lower() in json.dumps(l).lower():
            hits.append(("REMOVED", l.get("id"), l.get("year"), l.get("make"), l.get("model"), l.get("price"), l.get("url")))
    return hits

print("=== CANDIDATE DEDUPE AGAINST listings.json & seen ===")
for kw in ["9578-atl", "ramona", "u1970", "maxmotive", "short box square body", "uniqueclassiccars", "mankato", "1986-chevrolet-k10-1", "v22456", "1985-chevrolet-k10-4x4", "1983-chevrolet-c20-scottsdale-4x4-conversion"]:
    h = search_ldb(kw)
    s_hits = [u for u in seen_raw if kw.lower() in u.lower()]
    print(f"  '{kw}': ldb={len(h)}, seen={len(s_hits)}")
    for x in h[:5]: print("    LDB:", x)
    for x in s_hits[:5]: print("    SEEN:", x)

print("\n=== CLASSIC CAR DEALS CHEVY K (4WD 1967-1987, $18k-$55k) ===")
txt = open("/cursor/stores/user/grok-bot/agents/a90d5682-b7fb-459e-975b-d97f2a366439/assets/01MA4W84R3RDJXHE9TT7G6CD9Y.txt").read()
blocks = txt.split("New Arrival")
for b in blocks:
    if "4WD" in b or "4x4" in b or "4X4" in b or "K10" in b or "K20" in b:
        ym = re.search(r'\b(196[7-9]|197[0-9]|198[0-7])\s+Chevrolet\b', b)
        pm = re.search(r'\$([0-9,]+)', b)
        if ym and pm:
            price = int(pm.group(1).replace(",", ""))
            if 18000 <= price <= 55000:
                lines = [l.strip() for l in b.splitlines() if l.strip()]
                title = lines[0] if lines else ""
                desc = lines[1][:120] if len(lines) > 1 else ""
                loc = next((l for l in lines if ", US" in l), "")
                print(f"  ${price:,} | {title} | {loc} | {desc}")

print("\n=== BIRD IMPORTS PRICES ===")
bird = open("/workspace/k10-dashboard/dec18/bird.html", errors="ignore").read()
for id_str in ["63942549", "62526795"]:
    idx = bird.find(id_str)
    if idx != -1:
        chunk = bird[max(0, idx-300):idx+800]
        pm = re.findall(r'\$[0-9,]+', chunk)
        print(f"  Bird ID {id_str}: prices near link = {pm}")

print("\n=== B&B AUTO SALES LINKS CHECK ===")
bnb = open("/workspace/k10-dashboard/dec18/bnb.html", errors="ignore").read()
bnb_urls = sorted(set(re.findall(r'/inventory/used-[^"\'\s<>]+', bnb)))
print(f"  bnb.html has {len(bnb_urls)} /inventory/used- links")
for u in bnb_urls:
    if any(k in u.lower() for k in ["k10", "k15", "k20", "197", "198"]):
        print("   ", u)
