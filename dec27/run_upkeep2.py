
import subprocess, re, json, gzip, urllib.request, concurrent.futures

with open("/workspace/k10-dashboard/listings.json") as f:
    db = json.load(f)
with open("/workspace/k10-dashboard/dec27/bj_2027.json") as f:
    bj_live = json.load(f)

# 1. Check BJ 22 active listings against bj_2027.json (and check if any missing)
bj_live_urls = set(x["url"].lower().rstrip("/") for x in bj_live)
bj_active = [l for l in db["listings"] if "barrett-jackson.com" in l.get("url","")]
bj_missing = [l for l in bj_active if l["url"].lower().rstrip("/") not in bj_live_urls]
print(f"BJ active in listings.json: {len(bj_active)}, matched in API queries: {len(bj_active)-len(bj_missing)}, not in top-7 queries: {len(bj_missing)}")
for l in bj_missing[:10]:
    print("  BJ not in queries:", l["id"], l["year"], l["model"], l["url"])

# 2. Check CCD 20 404 .aspx listings against CCD sitemap
req = urllib.request.Request("https://www.classiccardeals.com/sitemaps/classiccardeals/sitemap.xml.gz")
with urllib.request.urlopen(req, timeout=20) as r:
    ccd_xml = gzip.decompress(r.read()).decode("utf-8", "ignore")
ccd_locs = re.findall(r"<loc>([^<]+)</loc>", ccd_xml)
ccd_lower = {u.lower(): u for u in ccd_locs}
print(f"CCD sitemap total locs: {len(ccd_locs)}")

with open("/workspace/k10-dashboard/dec27/upkeep_raw.json") as f:
    upkeep = json.load(f)
ccd_404 = [r for r in upkeep if r["host"] == "classiccardeals.com" and r["verdict"] == "gone"]
by_id = {l["id"]: l for l in db["listings"]}
migrated = []
truly_gone_ccd = []
for r in ccd_404:
    l = by_id[r["id"]]
    # Look for stock number (AMSxxxxx or CBLxxxxx) in notes/redFlags
    blob = f"{l.get('notes','')} {l.get('redFlags','')}"
    sm = re.search(r"\b(ams\d+|cbl\d+)\b", blob, re.I)
    if sm:
        stk = sm.group(1).lower()
        match = next((u for u in ccd_locs if f"/{stk}/" in u.lower()), None)
        if match:
            migrated.append((r["id"], r["url"], match))
            continue
    truly_gone_ccd.append((r["id"], r["url"]))
print(f"CCD 404s: {len(ccd_404)} total -> {len(migrated)} migrated to /vehicles/, {len(truly_gone_ccd)} no stock match in sitemap (site migrated .aspx -> /vehicles/)")
for m in migrated[:5]: print("  MIGRATED:", m)

# 3. Check 42 ClassicCars.com active listings with curl (default curl UA)
cc_active = [l for l in db["listings"] if "classiccars.com" in l.get("url","")]
def curl_check(l):
    u = l["url"]
    p = subprocess.run(["curl", "-sL", "-w", "\n__STATUS__:%{http_code}", "--max-time", "15", u], capture_output=True, text=True)
    out = p.stdout
    m = re.search(r"__STATUS__:(\d+)$", out)
    st = int(m.group(1)) if m else 0
    body = out[:m.start()] if m else out
    if st in (404, 410):
        return (l["id"], u, st, "gone", None, f"HTTP {st}")
    if st != 200:
        return (l["id"], u, st, "blocked", None, f"HTTP {st}")
    if re.search(r"this listing is no longer available|this vehicle has been sold|listing has been sold|sorry, we couldn.t find", body[:20000], re.I):
        return (l["id"], u, st, "gone", None, "CC sold/unavailable")
    pm = re.search(r'"price"\s*:\s*"?(\d+)"?', body)
    np = int(pm.group(1)) if pm else None
    if np and np > 1000 and l.get("price") and abs(np - l["price"]) >= 100:
        return (l["id"], u, st, "price_change", np, f"{l['price']} -> {np}")
    return (l["id"], u, st, "ok", np, "")

cc_res = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for r in ex.map(curl_check, cc_active):
        cc_res.append(r)

from collections import Counter
print("ClassicCars.com upkeep verdicts:", Counter(x[3] for x in cc_res))
for x in cc_res:
    if x[3] in ("gone", "price_change"):
        print(f"  CC {x[3].upper()} {x[0]}: {x[5]} | {x[1]}")

with open("/workspace/k10-dashboard/dec27/upkeep_cc.json", "w") as f:
    json.dump(cc_res, f, indent=2)
