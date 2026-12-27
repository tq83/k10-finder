
import urllib.request, urllib.error, re, json, concurrent.futures

def fetch(url, timeout=15):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")[:2000]
    except Exception as e:
        return 0, str(e)[:200]

# Load seen set
with open("/workspace/k10-dashboard/listings.json") as f:
    db = json.load(f)
with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen_lines = f.read().splitlines()

from urllib.parse import urlparse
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
    if re.search(r"blazer|jimmy|suburban|camaro|corvette|chevelle|el-camino|nova|impala|monte-carlo|malibu|caprice|c-?10|c-?20|c-?30|k-?20|k-?30|k2500|k3500|c1500|c2500|3500|2500", t) and not re.search(r"k-?10|k-?15|v-?10|v-?15|k1500|v1500", t):
        return False
    return bool(re.search(r"k-?10|k-?15|v-?10|v-?15|k1500|v1500|4x4|4wd|sierra|silverado|scottsdale|cheyenne|1500|pickup|truck", t))

# Check sitemaps and inventory pages
targets = [
    ("grauto_sm", "https://www.grautogallery.com/sitemap.xml"),
    ("grauto_rb", "https://www.grautogallery.com/robots.txt"),
    ("unique_rb", "https://www.uniqueclassiccars.com/robots.txt"),
    ("gateway_rb", "https://www.gatewayclassiccars.com/robots.txt"),
    ("vanguard_rb", "https://www.vanguardmotorsales.com/robots.txt"),
    ("volo_rb", "https://www.volocars.com/robots.txt"),
    ("streetside_rb", "https://www.streetsideclassics.com/robots.txt"),
    ("fastlane_rb", "https://www.fastlanecars.com/robots.txt"),
    ("ccd_rb", "https://www.classiccardeals.com/robots.txt"),
    ("bnb_sm", "https://www.bnbautosales.com/sitemap.xml"),
    ("fourbie_sm", "https://www.fourbieexchange.com/sitemap.xml"),
    ("pc_sm", "https://www.pcclassiccars.com/sitemap.xml"),
    ("bird_sm", "https://www.birdimportstx.com/sitemap.xml"),
    ("davis4x4_sm", "https://www.davis4x4.com/sitemap.xml"),
    ("hagerty_sm", "https://www.hagerty.com/marketplace/sitemap.xml"),
]

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch, u): (n, u) for n, u in targets}
    for fut in concurrent.futures.as_completed(futs):
        n, u = futs[fut]
        st, body = fut.result()
        if n.endswith("_rb"):
            sms = [l.strip() for l in body.splitlines() if "sitemap" in l.lower()]
            print(f"{n}: status={st} sitemaps={sms[:5]}")
        else:
            locs = re.findall(r"<loc>([^<]+)</loc>", body)
            hits = [x for x in locs if is_target(x)]
            unseen = [x for x in hits if norm(x) not in seen]
            sub_sms = [x for x in locs if "sitemap" in x.lower() or x.endswith(".xml")]
            print(f"{n}: status={st} locs={len(locs)} sub_sms={len(sub_sms)} hits={len(hits)} unseen={len(unseen)}")
            for x in sub_sms[:5]: print("  SUB_SM:", x)
            for x in unseen[:15]: print("  UNSEEN:", x)
