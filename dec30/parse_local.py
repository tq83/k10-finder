
import re, json, html

def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>", " ", s))).strip()

# 1. Worldwide Vintage Autos (6 saved HTMLs)
print("=== WORLDWIDE VINTAGE AUTOS ===")
ww_out = []
for tag in ["ww_11633", "ww_11278", "ww_11755", "ww_11430", "ww_11606", "ww_11718"]:
    body = open(f"/workspace/k10-dashboard/dec30/cand_{tag}.html").read()
    txt = clean(body)
    # Find price, year, VIN, mileage, engine, trans, drivetrain, description
    # Look for JSON-LD or main vehicle details
    ld = re.findall(r'<script type="application/ld\+json"[^>]*>([\s\S]*?)</script>', body)
    imgs = list(dict.fromkeys(re.findall(r'https://[^"\s<>]+\.(?:jpg|jpeg|webp)', body, re.I)))
    imgs = [i for i in imgs if "worldwide" in i.lower() or "cloudfront" in i.lower() or "amazonaws" in i.lower() or "dealer" in i.lower() or "vehicles" in i.lower()]
    imgs = [i for i in imgs if not any(x in i.lower() for x in ("logo", "icon", "thumb", "favicon", "placeholder"))]
    # Find specs section after "Vehicle Details" or "Specifications" or price
    pm = re.search(r"\$[\d,]{5,6}", txt)
    idx = txt.find("Vehicle Details") if "Vehicle Details" in txt else (pm.start() if pm else 0)
    snippet = txt[max(0, idx-100):idx+1200]
    is_sold = bool(re.search(r"\bsold\b", txt[max(0, idx-200):idx+400], re.I))
    ww_out.append({"tag": tag, "sold": is_sold, "imgs": imgs[:15], "snippet": snippet, "ld": ld[:1]})
    print(f"  {tag} sold={is_sold} imgs={len(imgs)} | {snippet[:300]}")

# 2. Fourbie Exchange (3 saved HTMLs)
print("\n=== FOURBIE EXCHANGE ===")
for tag in ["fb_82gmc", "fb_85k10mi", "fb_85k10nc"]:
    body = open(f"/workspace/k10-dashboard/dec30/cand_{tag}.html").read()
    txt = clean(body)
    idx = txt.find("Back to Listings")
    snippet = txt[idx:idx+1200] if idx >= 0 else txt[:1200]
    imgs = list(dict.fromkeys(re.findall(r'https://[^"\s<>]+\.(?:jpg|jpeg|webp)', body, re.I)))
    imgs = [i for i in imgs if not any(x in i.lower() for x in ("logo", "icon", "avatar", "favicon", "gravatar"))]
    print(f"  {tag} imgs={len(imgs)} | {snippet[:420]}")

# 3. Hagerty 1974 K-10
print("\n=== HAGERTY 1974 K-10 ===")
body = open("/workspace/k10-dashboard/dec30/cand_hag_74k10.html").read()
nd = re.search(r'<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)</script>', body)
if nd:
    j = json.loads(nd.group(1))
    apollo = j.get("props",{}).get("pageProps",{}).get("__APOLLO_STATE__",{})
    for k, v in apollo.items():
        if isinstance(v, dict) and any(x in k for x in ("MarketplaceListing", "HdcPublicVehicle", "Location")):
            print("  HAG KEY:", k, json.dumps(v)[:450])
    # Extract images from apollo
    hag_imgs = list(dict.fromkeys(re.findall(r'https://[^"\s<>\\]+\.(?:jpg|jpeg|webp)', nd.group(1), re.I)))
    hag_imgs = [i for i in hag_imgs if "hagerty" in i.lower() or "cloudinary" in i.lower() or "imgix" in i.lower() or "amazonaws" in i.lower()]
    print("  HAG IMGS:", len(hag_imgs), hag_imgs[:5])

# 4. Davis 4x4 vs Davis Auto Sales
print("\n=== DAVIS 4x4 (d_davis4x4.html) ===")
d4 = open("/workspace/k10-dashboard/dec30/d_davis4x4.html").read()
d4_txt = clean(d4)
# Extract all stock numbers and prices from d_davis4x4.html
d4_cards = re.findall(r'(19(?:6[7-9]|7\d|8[0-7])[^$]{0,180}\$[\d,]{5,6}[^$]{0,120})', d4_txt)
for c in d4_cards[:20]:
    if re.search(r"k10|k-10|k15|v10|squarebody|4x4|chevrolet|gmc", c, re.I) and not re.search(r"suburban|blazer|jimmy|c20|c30|k20|k30|dually", c, re.I):
        print("  D4X4:", c[:200])

# Check which Davis stock numbers are already in listings.json
db = json.load(open("/workspace/k10-dashboard/listings.json"))
davis_db = [l for l in db["listings"] if "davis" in l.get("url","").lower()]
print("Davis in listings.json:", [(l["id"], l["year"], l["model"], l["price"], l["url"]) for l in davis_db])

# 5. CL Roseville full desc check (is it 2WD or 4WD?)
print("\n=== CL ROSEVILLE ===")
rose = open("/workspace/k10-dashboard/dec30/cand_cl_roseville.html").read()
bm = re.search(r'id="postingbody"[^>]*>([\s\S]*?)</section>', rose, re.I)
print("  ROSE:", clean(bm.group(1))[:600] if bm else "")
