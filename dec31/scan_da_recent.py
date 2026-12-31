
import urllib.request, gzip, re, json, concurrent.futures
from urllib.parse import urlparse

def fetch_xml(url, timeout=20):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            if url.endswith(".gz") or raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            return r.status, raw.decode("utf-8", "ignore")
    except Exception as e:
        return 0, ""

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

# 1. Check Gateway sub-sitemaps
st, gw_idx = fetch_xml("https://www.gatewayclassiccars.com/sitemap.xml")
gw_subs = re.findall(r"<loc>([^<]+)</loc>", gw_idx)
print("Gateway sub-sitemaps:", len(gw_subs), gw_subs[:10])
gw_veh_subs = [s for s in gw_subs if "vehicle" in s.lower() or "inventory" in s.lower() or "scottsdale" in s.lower() or "car" in s.lower()]
print("Gateway vehicle/scottsdale subs:", gw_veh_subs[:15])

# 2. Check lastmod in DealerAccelerate sitemaps
da_maps = [
    ("volo", "https://www.volocars.com/sitemaps/volo/sitemap.xml.gz"),
    ("fastlane", "https://www.fastlanecars.com/sitemaps/fastlane/sitemap.xml.gz"),
    ("grauto", "https://grautogallery.com/sitemaps/ag/sitemap.xml.gz"),
    ("unique", "https://www.uniquemankato.com/sitemaps/mankato_mankato/sitemap.xml.gz"),
    ("vanguard", "https://www.vanguardmotorsales.com/sitemaps/vanguard/sitemap.xml.gz"),
    ("ccd", "https://www.classiccardeals.com/sitemaps/classiccardeals/sitemap.xml.gz"),
    ("streetside", "https://www.streetsideclassics.com/sitemaps/streetside/sitemap.xml.gz"),
]

recent_candidates = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
    futs = {ex.submit(fetch_xml, u): n for n, u in da_maps}
    for fut in concurrent.futures.as_completed(futs):
        n = futs[fut]
        st, body = fut.result()
        # Parse <url><loc>...</loc><lastmod>...</lastmod></url>
        entries = re.findall(r"<url>\s*<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]+)</lastmod>)?", body)
        hits = [(loc, lm) for loc, lm in entries if is_target(loc) and norm(loc) not in seen]
        # Sort by lastmod desc, then take recent (>= 2026-12-01) or top 12 by lastmod
        recent = [x for x in hits if x[1] >= "2026-12-01"]
        if not recent and hits:
            # Sort by numeric ID or lastmod
            recent = sorted(hits, key=lambda x: x[1], reverse=True)[:10]
        recent_candidates[n] = recent
        print(f"{n:12s}: unseen_hits={len(hits):3d}, lastmod>=2026-12-01={len([x for x in hits if x[1]>='2026-12-01']):3d}")
        for loc, lm in recent[:10]:
            print(f"   [{lm[:10]}] {loc}")
        if len(recent) > 10:
            print(f"   ... (+{len(recent)-10} more)")

with open("/workspace/k10-dashboard/dec31/da_recent.json", "w") as f:
    json.dump(recent_candidates, f, indent=2)
