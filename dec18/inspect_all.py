import re, json, os, glob

OUT = "/workspace/k10-dashboard/dec18"
ASSETS = "/cursor/stores/user/grok-bot/agents/a90d5682-b7fb-459e-975b-d97f2a366439/assets"

with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen = set(line.strip().rstrip('/').lower() for line in f if line.strip())

with open("/workspace/k10-dashboard/listings.json") as f:
    ldb = json.load(f)

print("=== CHECKING WEBFETCH ASSETS FOR K10/K15/K20/V10/4X4 SQUAREBODIES ===")
for p in sorted(glob.glob(f"{ASSETS}/*.txt")):
    txt = open(p).read()
    first_line = txt.splitlines()[0] if txt else ""
    if "Content from" not in first_line: continue
    print(f"\n--- Asset: {first_line} ---")
    lines = txt.splitlines()
    for i, line in enumerate(lines):
        if re.search(r'\b(k10|k-10|k15|k-15|k1500|k20|k-20|v10|v1500|k2500|scottsdale|cheyenne|silverado|sierra)\b', line, re.I):
            if re.search(r'\b(196[7-9]|197[0-9]|198[0-7]|k10|k-10|k15|k-15|k1500|k20|k-20|v10)\b', line, re.I):
                ctx = " | ".join(l.strip() for l in lines[max(0,i-2):min(len(lines),i+5)] if l.strip())
                if any(bad in ctx.lower() for bad in ["199", "200", "201", "202", "corvette", "camaro", "chevelle", "suburban", "blazer", "jimmy", "c10", "c-10", "c20", "c30", "r10", "r20", "r30"]):
                    # keep only if explicitly 4x4 or k10/k15/k20/v10
                    if not re.search(r'\b(k10|k-10|k15|k-15|k1500|k20|k-20|v10|4x4|4wd)\b', ctx, re.I):
                        continue
                print(f"  L{i}: {ctx[:220]}")

print("\n=== CHECKING BAT HTML STRUCTURE ===")
for fn in ["bat_ck_73_91.html", "bat_ck_67_72.html", "bat_gmc_73_91.html", "bat_gmc_67_72.html"]:
    txt = open(f"{OUT}/{fn}").read()
    # BaT uses data-auctions or auctionsCurrent or var auctions
    m = re.search(r'id="auctions-current-container".*?</div>', txt, re.S)
    # Search for "current_bid" or "listing-card"
    cards = re.findall(r'data-bind="[^"]*".*?https://bringatrailer\.com/listing/([a-z0-9-]+)/', txt[:150000])
    m2 = re.search(r'auctionsCurrent\s*:\s*(\[.*?\])\s*,\s*auctions', txt, re.S)
    if not m2:
        m2 = re.search(r'"items"\s*:\s*(\[\{"id":\d+.*?\])\s*,\s*"', txt, re.S)
    if m2:
        try:
            arr = json.loads(m2.group(1))
            print(f"  {fn}: {len(arr)} current items")
            for a in arr:
                u = a.get("url", "")
                print(f"    [{'SEEN' if u.rstrip('/').lower() in seen else 'NEW '}] ${a.get('current_bid')} | {a.get('title')} | {u}")
        except Exception as e:
            print(f"  {fn}: parse err {e}")
    else:
        # just find all occurrences of bringatrailer.com/listing/ in the JSON blob
        idx = txt.find("auctions-current")
        print(f"  {fn}: auctions-current at {idx}")
