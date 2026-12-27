
import urllib.request, re, json, html, concurrent.futures

def fetch(url, timeout=18):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", "ignore")

targets = [
    ("cl_ramona", "https://www.craigslist.org/view/d/ramona-1973-chevrolet-k10-4x4-short-bed/vXNwGovb719Q7nEvUHY21t"),
    ("cl_tucson", "https://www.craigslist.org/view/d/tucson-1974-silverado/13mcqjUETkcTeKyqoESihD"),
    ("cl_roseville", "https://www.craigslist.org/view/d/roseville-1978-chevrolet-k-10-classic/aeRVW8sbaTRvsy2atMwLYU"),
    ("ww_11633", "https://www.worldwidevintageautos.com/vehicles/11633/1969-gmc-k10"),
    ("ww_11278", "https://www.worldwidevintageautos.com/vehicles/11278/1986-gmc-sierra"),
    ("ww_11755", "https://www.worldwidevintageautos.com/vehicles/11755/1972-gmc-1500"),
    ("ww_11430", "https://www.worldwidevintageautos.com/vehicles/11430/1977-gmc-sierra"),
    ("ww_11606", "https://www.worldwidevintageautos.com/vehicles/11606/1980-chevrolet-silverado-k10"),
    ("ww_11718", "https://www.worldwidevintageautos.com/vehicles/11718/1972-gmc-k1500"),
    ("fb_82gmc", "https://www.fourbieexchange.com/listing/1982-gmc-sierra"),
    ("fb_85k10mi", "https://www.fourbieexchange.com/listing/1985-chevrolet-k-10"),
    ("fb_85k10nc", "https://www.fourbieexchange.com/listing/1985-chevrolet-k10-4x4"),
    ("hag_74k10", "https://www.hagerty.com/marketplace/classified/1974-chevy-k-10/ab9f3155-b8a8-4ea1-8318-7a91c94d31c7"),
    ("hag_79scot", "https://www.hagerty.com/marketplace/classified/1979-chevrolet-scottsdale/b23f6aed-bf0e-4096-8efa-f0af432bf031"),
]

def extract_one(item):
    tag, url = item
    try:
        st, body = fetch(url)
    except Exception as e:
        return {"tag": tag, "url": url, "err": str(e)}
    with open(f"/workspace/k10-dashboard/dec27/cand_{tag}.html", "w") as f:
        f.write(body)
    title = re.search(r"<title>([^<]+)</title>", body, re.I)
    title = html.unescape(title.group(1)).strip() if title else ""
    txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>", " ", body)))

    imgs = []
    if tag.startswith("cl_"):
        # CL images
        imgs = list(dict.fromkeys(re.findall(r"https://images\.craigslist\.org/[A-Za-z0-9_]+_600x450\.jpg|https://images\.craigslist\.org/[A-Za-z0-9_]+_1200x900\.jpg", body)))
        if not imgs:
            imgs = list(dict.fromkeys(re.findall(r"https://images\.craigslist\.org/[^\s<>]+\.jpg", body)))
        # CL postingbody
        bm = re.search(r'id="postingbody"[^>]*>([\s\S]*?)</section>', body, re.I)
        desc = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", bm.group(1)))).strip() if bm else txt[:1200]
        # CL attrgroup
        attrs = re.findall(r'<div class="attr[^"]*"[^>]*>([\s\S]*?)</div>', body)
        attrs_clean = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", a))).strip() for a in attrs]
        # CL lat/lng
        lat = re.search(r'data-latitude="([^"]+)"', body)
        lng = re.search(r'data-longitude="([^"]+)"', body)
        return {"tag": tag, "url": url, "title": title, "lat": lat.group(1) if lat else None, "lng": lng.group(1) if lng else None, "attrs": attrs_clean[:18], "desc": desc[:1000], "imgs": imgs[:15]}

    elif tag.startswith("ww_"):
        imgs = list(dict.fromkeys(re.findall(r"https://cdn\.dealeraccelerate\.com/worldwide/[^\s<>]+", body)))
        imgs = [i for i in imgs if "/1920x1440/" in i or "/1280x960/" in i or "/1024x768/" in i or "/800x600/" in i or not any(x in i for x in ("logo", "icon", "150x", "200x", "thumb"))]
        # Extract specs block
        m_idx = txt.find("Stock #")
        spec = txt[m_idx:m_idx+1400] if m_idx >= 0 else txt[:1400]
        return {"tag": tag, "url": url, "title": title, "spec": spec, "imgs": imgs[:15]}

    elif tag.startswith("fb_"):
        imgs = list(dict.fromkeys(re.findall(r"https://[^\s<>]+fourbie[^\s<>]+\.(?:jpg|jpeg|webp)", body, re.I)))
        if not imgs:
            imgs = list(dict.fromkeys(re.findall(r"https://[^\s<>]+\.(?:jpg|jpeg|webp)", body, re.I)))
            imgs = [i for i in imgs if not any(x in i.lower() for x in ("logo", "icon", "avatar", "favicon", "32x32", "150x150"))]
        m_idx = txt.find("Overview") if "Overview" in txt else 0
        spec = txt[m_idx:m_idx+1500]
        return {"tag": tag, "url": url, "title": title, "spec": spec, "imgs": imgs[:15]}

    elif tag.startswith("hag_"):
        nd = re.search(r'<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)</script>', body)
        info = {}
        if nd:
            j = json.loads(nd.group(1))
            apollo = j.get("props",{}).get("pageProps",{}).get("__APOLLO_STATE__",{})
            for k, v in apollo.items():
                if isinstance(v, dict) and (v.get("vin") or v.get("askingPrice") or v.get("description") or v.get("mileage")):
                    info[k] = {kk: vv for kk, vv in v.items() if kk in ("title","year","make","model","vin","mileage","mileageUnit","askingPrice","price","location","city","state","transmission","engine","drivetrain","exteriorColor","interiorColor","status","description")}
            imgs = list(dict.fromkeys(re.findall(r"https://images\.hagerty\.com/[^\s<>]+", nd.group(1))))
        return {"tag": tag, "url": url, "title": title, "apollo": info, "imgs": imgs[:15]}

out = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for r in ex.map(extract_one, targets):
        out.append(r)

with open("/workspace/k10-dashboard/dec27/cand_extracted.json", "w") as f:
    json.dump(out, f, indent=2)

for r in out:
    print(f"=== {r['tag']} | imgs={len(r.get('imgs',[]))} | {r.get('title','')[:70]} ===")
    if "attrs" in r:
        print("  ATTRS:", " | ".join(r["attrs"][:10]))
        print("  DESC:", r["desc"][:320])
    elif "spec" in r:
        print("  SPEC:", r["spec"][:380])
    elif "apollo" in r:
        print("  APOLLO:", json.dumps(r["apollo"])[:450])
