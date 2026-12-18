import re, json, os, glob, datetime, urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = "/workspace/k10-dashboard/dec18"
ASSETS = "/cursor/stores/user/grok-bot/agents/a90d5682-b7fb-459e-975b-d97f2a366439/assets"

with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen = set(re.sub(r'^https?://(www\.)?', '', line.strip().rstrip('/').lower()) for line in f if line.strip())

def norm(u):
    return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())

def is_seen(u):
    return norm(u) in seen

print("=== 1. BRING A TRAILER LIVE AUCTIONS ===")
try:
    req = urllib.request.Request("https://bringatrailer.com/auctions/")
    with urllib.request.urlopen(req, timeout=25) as r:
        s = r.read().decode("utf-8", errors="ignore")
    open(f"{OUT}/bat_auctions.html", "w").write(s)
    idx = s.index("auctionsCurrentInitialData = ") + len("auctionsCurrentInitialData = ")
    d, _ = json.JSONDecoder().raw_decode(s[idx:])
    items = d["items"]
    print(f"Total live BaT auctions: {len(items)}")
    tz = datetime.timezone(datetime.timedelta(hours=-7))
    for it in items:
        t = it["title"]
        if re.search(r'(?i)(chevrolet|gmc|chevy)', t) and re.search(r'(?i)\b(k10|k20|k15|k1500|k2500|k25|v10|v15|c/k|4x4|4×4|pickup|sierra|silverado|scottsdale|cheyenne|squarebody)\b', t):
            ym = re.search(r'(19\d\d)', t)
            if not ym: continue
            y = int(ym.group(1))
            if y < 1967 or y > 1987: continue
            if re.search(r'(?i)\b(blazer|jimmy|suburban|c10|c20|c30|r10|r20|r30|el camino|corvette|camaro)\b', t) and not re.search(r'(?i)\b(k10|k20|k15|k1500|v10|4x4|4×4)\b', t):
                continue
            st = "SEEN" if is_seen(it["url"]) else "NEW "
            end = datetime.datetime.fromtimestamp(it["timestamp_end"], tz).strftime("%Y-%m-%dT%H:%M:%S-07:00")
            print(f"  [{st}] ${it.get('current_bid')} | {t} | ends {end} | {it['url']}")
except Exception as e:
    print("BaT error:", e)

print("\n=== 2. DAVIS AUTO SALES (davisautosales.com/square_body_inventory) ===")
def parse_davis(path):
    s = open(path, errors="ignore").read()
    out = {}
    for blk in s.split("<!-- Result Item -->")[1:]:
        t = re.search(r'class="result-item-title[^>]*>\s*<a href="([^"]+)">([^<]+)', blk)
        p = re.search(r'class="vehicle-age">([^<]*)', blk)
        st = re.search(r'Stock #:<br>\s*<strong>([^<]+)', blk)
        vin = re.search(r'data-vin="([^"]*)"', blk)
        mi = re.search(r'Miles:<br>\s*<strong>([^<]+)', blk)
        if st:
            u = t.group(1) if t else ""
            if u.startswith("/"): u = "https://www.davisautosales.com" + u
            out[st.group(1).strip()] = {
                "title": t.group(2).strip() if t else "",
                "price": p.group(1).strip() if p else "",
                "vin": vin.group(1).strip() if vin else "",
                "miles": mi.group(1).strip() if mi else "",
                "url": u,
            }
    return out

d_now = parse_davis(f"{OUT}/davis_sq.html")
d_prev = parse_davis("/workspace/k10-dashboard/dec17/d_davisautosales_com_square_body_inventory.html")
print(f"Davis count: now={len(d_now)}, dec17={len(d_prev)}")
for k, v in sorted(d_now.items()):
    flag = ""
    if k not in d_prev: flag = "NEW_SINCE_DEC17"
    elif d_prev[k]["price"] != v["price"]: flag = f"PRICE_CHG {d_prev[k]['price']} -> {v['price']}"
    sflag = "SEEN" if is_seen(v["url"]) else "UNSEEN"
    print(f"  {k:8s} | {v['price']:14s} | {v['miles']:10s} | {v['title']} | {sflag} {flag} | {v['url']}")
for k in d_prev:
    if k not in d_now:
        print(f"  GONE_SINCE_DEC17: {k} | {d_prev[k]}")

print("\n=== 3. WEBFETCH ASSETS SCAN (Vanguard, Volo, Worldwide, GR Auto, CCD) ===")
for p in sorted(glob.glob(f"{ASSETS}/*.txt")):
    txt = open(p, errors="ignore").read()
    m = re.search(r'# Content from (\S+)', txt)
    if not m: continue
    src = m.group(1)
    if not any(d in src for d in ["vanguard", "volo", "worldwide", "grautogallery", "classiccardeals"]):
        continue
    print(f"\n--- {src} ---")
    lines = txt.splitlines()
    for i, line in enumerate(lines):
        if re.search(r'\b(196[7-9]|197[0-9]|198[0-7])\s+(Chevrolet|GMC)\b', line, re.I) or re.search(r'\b(K10|K-10|K15|K-15|K1500|K20|K-20|V10|V1500)\b', line, re.I):
            ctx = " | ".join(l.strip() for l in lines[max(0,i-1):min(len(lines),i+6)] if l.strip())
            if re.search(r'(?i)\b(corvette|camaro|chevelle|impala|nova|monte carlo|el camino|malibu|caprice|bel air|suburban|blazer|jimmy|van|caballero|sprint|c10|c-10|c20|c30|r10|r20|r30)\b', ctx):
                if not re.search(r'(?i)\b(k10|k-10|k15|k-15|k1500|k20|k-20|v10|4x4|4wd)\b', ctx):
                    continue
            print(f"  L{i}: {ctx[:260]}")
