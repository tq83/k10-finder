
import re, json, html, urllib.request

db = json.load(open("/workspace/k10-dashboard/listings.json"))
all_db = db["listings"] + db["comps"] + db["removed"]

# 1. Compare cl_tucson vs k10-325
k325 = next((x for x in all_db if x.get("id") == "k10-325"), None)
print("=== k10-325 (for comparison with cl_tucson) ===")
print(json.dumps({k: k325.get(k) for k in ("id","year","make","model","trim","engine","transmission","price","mileage","location","notes","condition")}, indent=2) if k325 else "not found")

# 2. Check grauto_83k10 and grauto_84k10 full markdown + check for dupes in all_db by year+mileage/color/stock
for name in ("wf_grauto_83k10.md", "wf_grauto_84k10.md"):
    md = open(f"/workspace/k10-dashboard/dec30/{name}").read()
    print(f"\n=== FULL {name} ===")
    print(md[:2200])

# Search all_db for 1983/1984 Michigan or GR Auto Gallery trucks
print("\n=== DB 1983/1984 MI/GR Auto matches ===")
for x in all_db:
    if x.get("year") in (1983, 1984) and ("michigan" in json.dumps(x).lower() or ", mi" in json.dumps(x).lower() or "gr auto" in json.dumps(x).lower() or "83,200" in json.dumps(x).lower() or "83200" in json.dumps(x).lower()):
        print(" ", x.get("id"), x.get("year"), x.get("model"), x.get("price"), x.get("mileage"), x.get("location"), x.get("url"))

# 3. Extract FULL Hagerty 1974 K-10 Apollo data
body = open("/workspace/k10-dashboard/dec30/cand_hag_74k10.html").read()
nd = re.search(r'<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)</script>', body)
if nd:
    apollo = json.loads(nd.group(1)).get("props",{}).get("pageProps",{}).get("__APOLLO_STATE__",{})
    print("\n=== HAGERTY 1974 K-10 FULL APOLLO ===")
    for k, v in apollo.items():
        if isinstance(v, dict) and any(x in k for x in ("MarketplaceListing", "HdcPublicVehicle", "HdcNextVehicle", "Location", "Listing")):
            print(" ", k, ":", json.dumps(v)[:600])

# 4. Query BJ API for the 5 unseen lots + extract full details & image URLs
bj_slugs = [
    "1971-chevrolet-k10-custom-pickup-306711",
    "1971-chevrolet-k10-pk-307233",
    "1986-chevrolet-k10-silverado-custom-pickup-306422",
    "1972-gmc-k1500-custom-pickup-306779",
    "1987-chevrolet-silverado-1500-pickup-306254",
]
print("\n=== BARRETT-JACKSON 5 UNSEEN LOTS ===")
bj_full = []
for q in ["K10", "K1500", "V1500"]:
    req = urllib.request.Request(f"https://www.barrett-jackson.com/api/docket?page=1&type=vehicle&size=100&slug=2027-scottsdale&q={q}")
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8", "ignore")).get("data", [])
    for item in data:
        a = item.get("attributes", item)
        if a.get("slug") in bj_slugs and not any(x["slug"] == a.get("slug") for x in bj_full):
            bj_full.append(a)

for a in bj_full:
    imgs = []
    # Check image fields
    for k in ("image", "images", "media", "photos", "gallery", "thumbnail", "hero_image"):
        if a.get(k):
            imgs.extend(re.findall(r'https://[^"\s<>]+\.(?:jpg|jpeg|webp|png)', json.dumps(a[k]), re.I))
    imgs = list(dict.fromkeys(imgs))
    print(f"  BJ {a.get('year')} {a.get('make')} {a.get('model')} | slug={a.get('slug')} | vin={a.get('vin')} | engine={a.get('engine_size')} | trans={a.get('transmission')} | color={a.get('exterior_color')} | reserve={a.get('reserve')} | imgs={len(imgs)}")
    print("    keys:", [k for k in a.keys() if "img" in k.lower() or "photo" in k.lower() or "pic" in k.lower() or "media" in k.lower() or "url" in k.lower()])
    print("    desc:", (a.get("full_description") or a.get("short_description") or "")[:300])

with open("/workspace/k10-dashboard/dec30/bj_5_unseen.json", "w") as f:
    json.dump(bj_full, f, indent=2)
