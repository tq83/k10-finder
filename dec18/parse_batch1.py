import re, json, os

with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen = set(line.strip().rstrip('/').lower() for line in f if line.strip())

def is_seen(url):
    u = url.strip().rstrip('/').lower()
    if u in seen: return True
    u2 = re.sub(r'^https?://(www\.)?', '', u)
    for s in seen:
        if re.sub(r'^https?://(www\.)?', '', s) == u2:
            return True
    return False

OUT = "/workspace/k10-dashboard/dec18"

print("=== 1. BaT LIVE AUCTIONS ===")
for fn in ["bat_ck_73_91.html", "bat_ck_67_72.html", "bat_gmc_73_91.html", "bat_gmc_67_72.html"]:
    p = f"{OUT}/{fn}"
    if not os.path.exists(p): continue
    txt = open(p).read()
    # Find live listings JSON or hrefs in listings-active
    # BaT embeds listings in JS: var auctions = ... or <a href="https://bringatrailer.com/listing/...">
    m = re.search(r'"items"\s*:\s*(\[.*?\])\s*,\s*"', txt)
    # Better: extract all /listing/ URLs near "current_bid" or in the first part before "Past Results"
    idx = txt.find("Completed Auctions")
    chunk = txt[:idx] if idx > 0 else txt
    # Look for JSON objects with url and title
    urls = sorted(set(re.findall(r'https://bringatrailer\.com/listing/[a-z0-9-]+/?', chunk)))
    # Filter to likely active by checking if there's an auctionsCurrent or listings-current section
    m_curr = re.search(r'listingsCurrent\s*=\s*(\[.*?\]);', txt, re.S)
    if m_curr:
        try:
            items = json.loads(m_curr.group(1))
            print(f"  {fn}: {len(items)} live auctions")
            for it in items:
                u = it.get("url", "")
                t = it.get("title", "")
                bid = it.get("current_bid", "")
                print(f"    [{'SEEN' if is_seen(u) else 'NEW '}] ${bid} | {t} | {u}")
        except Exception as e:
            print(f"  {fn}: JSON error {e}")
    else:
        # fallback: look for "active":true or similar
        matches = re.findall(r'"title":"([^"]+)","url":"(https:\\/\\/bringatrailer\.com\\/listing\\/[^"]+)"[^}]{0,400}?"active":true', txt)
        print(f"  {fn}: fallback found {len(matches)} active")
        for t, u in matches:
            u = u.replace("\\/", "/")
            print(f"    [{'SEEN' if is_seen(u) else 'NEW '}] {t} | {u}")

print("\n=== 2. BIRD IMPORTS ===")
txt = open(f"{OUT}/bird.html").read()
links = sorted(set(re.findall(r'href="(/vehicle-details/[^"]+)"', txt)))
for l in links:
    if any(k in l.lower() for k in ["k10", "k15", "k20", "v10", "chevrolet", "gmc", "sierra", "silverado", "scottsdale", "cheyenne"]):
        u = "https://www.birdimportstx.com" + l
        print(f"  [{'SEEN' if is_seen(u) else 'NEW '}] {u}")

print("\n=== 3. B&B AUTO SALES ===")
txt = open(f"{OUT}/bnb.html").read()
links = sorted(set(re.findall(r'href="(/inventory/[^"]+)"', txt)))
for l in links:
    if any(k in l.lower() for k in ["k10", "k15", "k20", "v10", "c10", "chevrolet", "gmc", "sierra", "silverado"]):
        u = "https://www.bnbautosales.com" + l
        print(f"  [{'SEEN' if is_seen(u) else 'NEW '}] {u}")

print("\n=== 4. DAVIS AUTO SALES (davisautosales.com/square_body_inventory) ===")
txt = open(f"{OUT}/davis_sq.html").read()
# Find vehicle titles/prices/links
links = sorted(set(re.findall(r'href="([^"]*(?:chevrolet|gmc|k10|k-10|k15|k20|k-20|v10|square)[^"]*)"', txt, re.I)))
for l in links:
    if l.startswith("/"): l = "https://www.davisautosales.com" + l
    if "davisautosales.com" in l or "davis4x4.com" in l:
        if any(x in l.lower() for x in [".css", ".js", ".png", ".jpg", "square_body_inventory"]): continue
        print(f"  [{'SEEN' if is_seen(l) else 'NEW '}] {l}")

print("\n=== 5. PC CLASSIC CARS ===")
txt = open(f"{OUT}/pcclassic.html").read()
links = sorted(set(re.findall(r'href="([^"]*(?:k10|k15|k20|v10|chevrolet|gmc)[^"]*)"', txt, re.I)))
for l in links:
    if l.startswith("/"): l = "https://www.pcclassiccars.com" + l
    if "pcclassiccars.com" in l and any(k in l.lower() for k in ["k10", "k15", "k20", "v10", "4x4", "gmc", "chevrolet"]):
        if any(x in l.lower() for x in [".css", ".js", ".png", ".jpg"]): continue
        print(f"  [{'SEEN' if is_seen(l) else 'NEW '}] {l}")

print("\n=== 6. HAGERTY ===")
txt = open(f"{OUT}/hagerty.html").read()
links = sorted(set(re.findall(r'href="(/marketplace/(?:auction|classified)/[^"]+)"', txt)))
print(f"  Found {len(links)} marketplace links")
for l in links:
    u = "https://www.hagerty.com" + l
    if any(k in l.lower() for k in ["k10", "k15", "k20", "v10", "chevrolet", "gmc", "sierra", "silverado", "c-k", "ck"]):
        print(f"  [{'SEEN' if is_seen(u) else 'NEW '}] {u}")

print("\n=== 7. FOURBIE HOME ===")
txt = open(f"{OUT}/fourbie_home.html").read()
links = sorted(set(re.findall(r'href="(/listing/[^"]+)"', txt)))
print(f"  Found {len(links)} listing links on home")
for l in links:
    u = "https://www.fourbieexchange.com" + l
    if any(k in l.lower() for k in ["k10", "k15", "k20", "v10", "chevrolet", "gmc", "sierra", "silverado"]):
        print(f"  [{'SEEN' if is_seen(u) else 'NEW '}] {u}")
