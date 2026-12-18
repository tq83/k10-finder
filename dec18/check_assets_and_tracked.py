import re, json, os

ASSETS = "/cursor/stores/user/grok-bot/agents/a90d5682-b7fb-459e-975b-d97f2a366439/assets"
files = {
    "vanguard": f"{ASSETS}/01MA4W1TSZ7H7B03TVM4WXVEX8.txt",
    "volo": f"{ASSETS}/01MA4W1W64KGCV7DT5P6GQJPYX.txt",
    "worldwide": f"{ASSETS}/01MA4W1VZYZH76N1FBQV5GAMRY.txt",
    "grauto": f"{ASSETS}/01MA4W1YC3K8C8QG6XBM82KQ8D.txt",
    "ccd_gmc": f"{ASSETS}/01MA4W4088T7TRT9C8HE08BHSA.txt",
}

for name, path in files.items():
    if not os.path.exists(path):
        print(f"MISSING {name}: {path}")
        continue
    lines = open(path, errors="ignore").read().splitlines()
    print(f"\n=== {name} ({len(lines)} lines) ===")
    seen_ctx = set()
    for i, line in enumerate(lines):
        if re.search(r'\b(K10|K-10|K15|K-15|K1500|K20|K-20|V10|V1500|4x4|4WD)\b', line, re.I):
            ctx = " | ".join(l.strip() for l in lines[max(0,i-3):min(len(lines),i+5)] if l.strip())
            if re.search(r'(?i)\b(chevrolet|chevy|gmc|k10|k-10|k15|k1500|k20|v10)\b', ctx):
                if re.search(r'(?i)\b(1988|1989|199\d|20\d\d|blazer|jimmy|suburban|tahoe|yukon|ford|bronco|jeep|dodge|ram|toyota|land cruiser)\b', ctx):
                    if not re.search(r'(?i)\b(196[7-9]|197[0-9]|198[0-7]).*(k10|k-10|k15|k1500|k20|v10)\b', ctx):
                        continue
                key = ctx[:80]
                if key not in seen_ctx:
                    seen_ctx.add(key)
                    print(f"  L{i}: {ctx[:260]}")

print("\n=== CHECK PC CLASSIC CARS HTML ===")
pc = open("/workspace/k10-dashboard/dec18/pcclassic.html", errors="ignore").read()
for m in re.finditer(r'(?i)(196[7-9]|197[0-9]|198[0-7])[^<]{0,60}(k10|k-10|k15|k20|v10|4x4|gmc|chevrolet)', pc):
    s = re.sub(r'\s+', ' ', pc[max(0,m.start()-60):m.end()+120])
    if any(k in s.lower() for k in ["k10", "k-10", "k15", "k20", "v10", "4x4"]):
        print("  PC:", s[:220])

print("\n=== CHECK TRACKED LISTINGS IN listings.json ===")
with open("/workspace/k10-dashboard/listings.json") as f:
    ldb = json.load(f)

queries = ["sparky", "birdimports", "bnbautosales", "davis", "streetside", "gateway", "uniqueclassic", "fourbie", "hagerty", "worldwide", "ramona", "9578-atl", "5387-phx", "9501-atl", "5437-nsh", "2161-phy", "2140-phy", "10050-stl", "10372-cha", "86c7419", "1273724", "1986-chevrolet-k10-1"]
for q in queries:
    matches = []
    for l in ldb["listings"]:
        blob = json.dumps(l).lower()
        if q in blob:
            matches.append((l.get("id"), l.get("year"), l.get("make"), l.get("model"), l.get("price"), l.get("url")))
    if matches:
        print(f"  Query '{q}': {len(matches)} active matches")
        for m in matches[:6]:
            print(f"    {m}")
