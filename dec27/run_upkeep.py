
import urllib.request, urllib.error, re, json, html, concurrent.futures
from urllib.parse import urlparse

def fetch(url, timeout=16):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, url, e.read().decode("utf-8", "ignore")[:2000]
    except Exception as e:
        return 0, url, str(e)[:150]

with open("/workspace/k10-dashboard/listings.json") as f:
    db = json.load(f)

SKIP_DOMAINS = ("facebook.com", "ebay.com", "hemmings.com", "classic.com", "carsandbids.com")
to_check = []
for l in db["listings"]:
    u = l.get("url", "")
    h = urlparse(u).hostname.lower().removeprefix("www.") if u else ""
    if any(h == d or h.endswith("." + d) for d in SKIP_DOMAINS):
        continue
    to_check.append(l)

print(f"Checking {len(to_check)} active listings...")

def check_listing(l):
    u = l["url"]
    st, final_u, body = fetch(u)
    h = urlparse(u).hostname.lower().removeprefix("www.")
    res = {"id": l["id"], "url": u, "host": h, "oldPrice": l.get("price"), "priceType": l.get("priceType"), "status": st, "finalUrl": final_u, "verdict": "ok", "newPrice": None, "note": ""}
    if st == 404 or st == 410:
        res["verdict"] = "gone"
        res["note"] = f"HTTP {st}"
        return res
    if st in (202, 403, 429, 0):
        res["verdict"] = "blocked"
        res["note"] = f"HTTP {st}"
        return res
    # Redirected to generic inventory/search/home page?
    if urlparse(final_u).path.rstrip("/") in ("", "/vehicles", "/inventory", "/listings", "/used-vehicles-boerne-tx", "/square_body_inventory"):
        res["verdict"] = "gone"
        res["note"] = f"Redirected to {final_u}"
        return res
    txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))
    head_txt = txt[:6000]
    # Check sold / removed patterns by host
    if h == "craigslist.org":
        if re.search(r"this posting has been deleted|this posting has expired|page not found", head_txt, re.I):
            res["verdict"] = "gone"
            res["note"] = "CL deleted/expired"
            return res
    elif h == "classiccars.com":
        if re.search(r"this listing is no longer available|listing has been sold|sorry, we couldn.t find|this vehicle has been sold", head_txt, re.I):
            res["verdict"] = "gone"
            res["note"] = "CC sold/unavailable"
            return res
        # Extract price from JSON-LD or meta
        pm = re.search(r'"price"\s*:\s*"?(\d+)"?', body)
        if pm:
            np = int(pm.group(1))
            if np > 1000 and l.get("price") and abs(np - l["price"]) >= 100:
                res["newPrice"] = np
                res["verdict"] = "price_change"
    elif h == "classiccardeals.com":
        if re.search(r"vehicle has been sold|sold!|listing not found|no longer available", head_txt, re.I) or "/Listing/" in u and "/vehicles/" not in final_u and "sold" in head_txt[:1500].lower():
            res["verdict"] = "gone"
            res["note"] = "CCD sold/gone"
            return res
        pm = re.search(r'\$([\d,]{5,7})', head_txt)
        if pm:
            np = int(pm.group(1).replace(",", ""))
            if np > 5000 and l.get("price") and abs(np - l["price"]) >= 100:
                res["newPrice"] = np
                res["verdict"] = "price_change"
    elif h in ("fourbieexchange.com", "bnbautosales.com", "birdimportstx.com", "worldwidevintageautos.com", "sparkysmachines.com"):
        if re.search(r"\bsold\b|this vehicle is sold|status:\s*sold|no longer available", head_txt[:3000], re.I):
            # Avoid false positive from nav links like "Sold Vehicles" or "Recently Sold"
            if re.search(r"(?:^|\s)(?:vehicle\s+)?sold!|price:\s*sold|status:\s*sold|this (?:vehicle|listing|truck) (?:is|has been) sold|marked as sold", head_txt[:4000], re.I):
                res["verdict"] = "gone"
                res["note"] = f"{h} sold"
                return res
    elif h == "hagerty.com":
        if re.search(r"listing has ended|auction ended|sold for|no longer available", head_txt[:4000], re.I):
            res["verdict"] = "gone"
            res["note"] = "Hagerty ended/sold"
            return res
    return res

results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(check_listing, to_check):
        results.append(r)

from collections import Counter
print("Verdicts:", Counter(r["verdict"] for r in results))
print("Blocked by host:", Counter(r["host"] for r in results if r["verdict"] == "blocked"))
print("\n--- GONE / SOLD ---")
for r in results:
    if r["verdict"] == "gone":
        print(f"  GONE {r['id']} ({r['host']}): {r['note']} | {r['url']}")
print("\n--- PRICE CHANGES ---")
for r in results:
    if r["verdict"] == "price_change":
        print(f"  PRICE {r['id']} ({r['host']}): {r['oldPrice']} -> {r['newPrice']} | {r['url']}")

with open("/workspace/k10-dashboard/dec27/upkeep_raw.json", "w") as f:
    json.dump(results, f, indent=2)
