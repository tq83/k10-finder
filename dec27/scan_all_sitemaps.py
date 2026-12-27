
import urllib.request, urllib.error, gzip, re, json, concurrent.futures
from urllib.parse import urlparse

def fetch_xml(url, timeout=20):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            if url.endswith(".gz") or raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            return r.status, raw.decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return 0, str(e)[:200]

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
    if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el-camino|nova|impala|monte-carlo|malibu|caprice|s-?10|s-?15|c-?10|c-?20|c-?30|k-?20|k-?30|k2500|k3500|c1500|c2500|3500|2500|dually|stepside-2wd|r10|r1500|r20|v20|v30|v2500", t) and not re.search(r"k-?10|k-?15|v-?10|v-?15|k1500|v1500", t):
        return False
    # Exclude explicit 2wd / k20 / k30 / c10 even if other words present
    if re.search(r"/(?:19\d\d-)?(?:chevrolet|gmc)-(?:c-?10|c-?20|c-?30|k-?20|k-?30|k-?2500|k-?3500|blazer|k5|jimmy|suburban|r10|r1500|v20|v30)", t):
        return False
    return bool(re.search(r"k-?10|k-?15|v-?10|v-?15|k1500|v1500|4x4|4wd|sierra|silverado|scottsdale|cheyenne|1500|pickup|truck", t))

sitemaps = [
    ("volo", "https://www.volocars.com/sitemaps/volo/sitemap.xml.gz"),
    ("fastlane", "https://www.fastlanecars.com/sitemaps/fastlane/sitemap.xml.gz"),
    ("gateway", "https://www.gatewayclassiccars.com/sitemap.xml"),
    ("grauto", "https://grautogallery.com/sitemaps/ag/sitemap.xml.gz"),
    ("unique", "https://www.uniquemankato.com/sitemaps/mankato_mankato/sitemap.xml.gz"),
    ("vanguard", "https://www.vanguardmotorsales.com/sitemaps/vanguard/sitemap.xml.gz"),
    ("ccd", "https://www.classiccardeals.com/sitemaps/classiccardeals/sitemap.xml.gz"),
    ("streetside", "https://www.streetsideclassics.com/sitemaps/streetside/sitemap.xml.gz"),
    ("bird", "https://www.birdimportstx.com/sitemap-vehicle.xml.gz"),
    ("bnb", "https://www.bnbautosales.com/sitemap_inventory.xml"),
    ("fourbie1", "https://fourbieexchange.com/sitemap/listings-1.xml"),
    ("fourbie2", "https://fourbieexchange.com/sitemap/listings-2.xml"),
    ("fourbie3", "https://fourbieexchange.com/sitemap/listings-3.xml"),
    ("hagerty", "https://www.hagerty.com/marketplace/server-sitemap.xml"),
]

results = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch_xml, u): (n, u) for n, u in sitemaps}
    for fut in concurrent.futures.as_completed(futs):
        n, u = futs[fut]
        st, body = fut.result()
        locs = re.findall(r"<loc>([^<]+)</loc>", body)
        # If it's a sitemap index, note sub-sitemaps
        sub = [x for x in locs if x.endswith(".xml") or x.endswith(".xml.gz")]
        hits = [x for x in locs if is_target(x) and "/sold/" not in x.lower()]
        unseen = [x for x in hits if norm(x) not in seen]
        results[n] = {"status": st, "locs": len(locs), "sub": sub[:5], "hits": len(hits), "unseen": unseen}
        print(f"{n:12s}: st={st} locs={len(locs):6d} sub={len(sub)} hits={len(hits):3d} unseen={len(unseen):3d}")
        for x in sub[:3]: print(f"   SUB: {x}")
        for x in unseen[:15]: print(f"   NEW: {x}")
        if len(unseen) > 15: print(f"   ... (+{len(unseen)-15} more)")

with open("/workspace/k10-dashboard/dec27/sitemap_unseen.json", "w") as f:
    json.dump(results, f, indent=2)
