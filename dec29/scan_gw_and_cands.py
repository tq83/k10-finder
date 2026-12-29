
import urllib.request, urllib.error, re, json, html, concurrent.futures
from urllib.parse import urlparse

def fetch(url, timeout=18):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:
        return 0, url, str(e)[:120]

with open("/workspace/k10-dashboard/listings.json") as f:
    db = json.load(f)
with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen_lines = f.read().splitlines()

def norm(u):
    try:
        p = urlparse(u.strip())
        return p.hostname.lower().removeprefix("www.") + p.path.rstrip("/").lower()
    except:
        return u.strip().lower()

seen = set()
for line in seen_lines:
    m = re.search(r"https?://\S+", line)
    if m: seen.add(norm(m.group(0)))
for arr in (db.get("listings",[]), db.get("comps",[]), db.get("removed",[])):
    for x in arr:
        if x.get("url"): seen.add(norm(x["url"]))

def is_target(u):
    t = u.lower()
    if not re.search(r"19(6[7-9]|7\d|8[0-7])", t): return False
    if not re.search(r"chevrolet|chevy|gmc|k10|k-10|k15|k-15|v10|v-10|v15|silverado|sierra", t): return False
    if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el-camino|nova|impala|monte-carlo|malibu|caprice|s-?10|s-?15|c-?10|c-?20|c-?30|k-?20|k-?30|k2500|k3500|c1500|c2500|3500|2500|dually|-rwd|r10|r1500|r20|v20|v30|v2500|caballero|g30", t):
        return False
    return bool(re.search(r"k-?10|k-?15|v-?10|v-?15|k1500|v1500|4x4|4wd|sierra|silverado|scottsdale|cheyenne|1500|pickup|truck", t))

# 1. Gateway VDP sitemaps
st, _, gw_idx = fetch("https://www.gatewayclassiccars.com/sitemap.xml")
gw_vdp = [u for u in re.findall(r"<loc>([^<]+)</loc>", gw_idx) if "-vdp.xml" in u]
print(f"=== GATEWAY VDP sitemaps: {len(gw_vdp)} ===")
gw_unseen = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for u, (st, _, body) in zip(gw_vdp, ex.map(fetch, gw_vdp)):
        locs = re.findall(r"<loc>([^<]+)</loc>", body)
        for loc in locs:
            if is_target(loc) and norm(loc) not in seen:
                gw_unseen.append(loc)
print(f"Gateway unseen target VDPs: {len(gw_unseen)}")
for x in gw_unseen[:25]: print("  GW:", x)

# 2. Top newest IDs from da_recent.json
with open("/workspace/k10-dashboard/dec29/da_recent.json") as f:
    da = json.load(f)
print("\n=== TOP NEWEST DEALERACCELERATE IDs ===")
da_top = {}
for k, items in da.items():
    # Sort by highest numeric ID in URL
    def id_key(pair):
        nums = re.findall(r"/vehicles/[^/]*?(\d+)", pair[0])
        return int(nums[0]) if nums else 0
    s = sorted(items, key=id_key, reverse=True)
    # For streetside, also grab all -phx ones
    top = [x[0] for x in s[:10]]
    if k == "streetside":
        phx = [x[0] for x in s if "-phx/" in x[0].lower()][:8]
        top = list(dict.fromkeys(phx + top))
    da_top[k] = top
    print(f"  {k}: {len(top)} newest (sample: {top[:4]})")

# 3. Inspect concrete unseen candidates (CL, Davis4x4, Worldwide, Fourbie, Hagerty)
candidates = [
    # CL
    ("cl", "https://www.craigslist.org/view/d/ramona-1973-chevrolet-k10-4x4-short-bed/vXNwGovb719Q7nEvUHY21t"),
    ("cl", "https://www.craigslist.org/view/d/roseville-1978-chevrolet-k-10-classic/aeRVW8sbaTRvsy2atMwLYU"),
    ("cl", "https://www.craigslist.org/view/d/fountain-hills-1981-chevrolet-short-bed/cujQTNvj4zEu37oSvydLEz"),
    ("cl", "https://www.craigslist.org/view/d/tucson-1974-silverado/13mcqjUETkcTeKyqoESihD"),
    # Davis 4x4
    ("davis4x4", "https://www.davis4x4.com/vehicle-details/1978-chevrolet-k10-squarebody-4x4-truck-80edebcec765304db7620644ec544d76"),
    ("davis4x4", "https://www.davis4x4.com/vehicle-details/1983-chevrolet-k-10-squarebody-stepside-4x4-truck-b6365d7b79617243a98654a13a31198e"),
    # Worldwide
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/11633/1969-gmc-k10"),
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/11278/1986-gmc-sierra"),
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/11755/1972-gmc-1500"),
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/11430/1977-gmc-sierra"),
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/11606/1980-chevrolet-silverado-k10"),
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/10520/1981-chevrolet-k10"),
    ("worldwide", "https://www.worldwidevintageautos.com/vehicles/11718/1972-gmc-k1500"),
    # Fourbie1
    ("fourbie", "https://www.fourbieexchange.com/listing/1982-gmc-sierra"),
    ("fourbie", "https://www.fourbieexchange.com/listing/1979-gmc-k1500-shortbox-4x4"),
    ("fourbie", "https://www.fourbieexchange.com/listing/1985-chevrolet-k-10"),
    ("fourbie", "https://www.fourbieexchange.com/listing/1985-chevrolet-k10-4x4"),
    # Hagerty
    ("hagerty", "https://www.hagerty.com/marketplace/classified/1974-chevy-k-10/ab9f3155-b8a8-4ea1-8318-7a91c94d31c7"),
    ("hagerty", "https://www.hagerty.com/marketplace/classified/1979-gmc-sierra-grand-1500/2bbe2ba5-8cb4-4de4-a8c6-0296b992d989"),
    ("hagerty", "https://www.hagerty.com/marketplace/classified/1979-chevrolet-scottsdale/b23f6aed-bf0e-4096-8efa-f0af432bf031"),
    ("hagerty", "https://www.hagerty.com/marketplace/auction/1971-gmc-1500/7hozJj9XHEtcOCgN0pkx2e"),
    ("hagerty", "https://www.hagerty.com/marketplace/auction/1985-gmc-k10/f3e4629e-03a4-410e-bdcd-da8d1e9744b1"),
    ("hagerty", "https://www.hagerty.com/marketplace/auction/1977-gmc-k1500-1%2F2-ton/6DNH8JPtLTmTWzXKvty6xT"),
]

print("\n=== CANDIDATE DETAIL CHECK ===")
def check_one(item):
    src, u = item
    st, final_u, body = fetch(u)
    if st != 200:
        return (src, u, st, "ERR", "", "")
    title = re.search(r"<title>([^<]+)</title>", body, re.I)
    t = html.unescape(title.group(1)).strip() if title else ""
    txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))
    prices = re.findall(r"\$[\d,]{4,7}", txt)
    sold = bool(re.search(r"\bsold\b|no longer available|auction ended|listing has ended|this vehicle has been sold", txt[:4000], re.I))
    is4x4 = bool(re.search(r"4x4|4wd|four[- ]wheel|k10|k-10|k15|k1500|v10|transfer case", txt, re.I))
    return (src, u, st, "SOLD" if sold else "ACTIVE", f"4x4={is4x4} prices={prices[:4]}", t[:90])

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for res in ex.map(check_one, candidates):
        print(f"  [{res[0]:9s}] st={res[2]} {res[3]:6s} {res[4]:45s} | {res[5]} | {res[1]}")

with open("/workspace/k10-dashboard/dec29/gw_and_da_top.json", "w") as f:
    json.dump({"gateway": gw_unseen, "da_top": da_top}, f, indent=2)
