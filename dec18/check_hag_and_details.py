import re, json, urllib.request

with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen = set(re.sub(r'^https?://(www\.)?', '', line.strip().rstrip('/').lower()) for line in f if line.strip())

def is_seen(u):
    return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower()) in seen

print("=== 1. HAGERTY URLS ===")
for q in ["make=GMC&model=K1500", "make=Chevrolet&model=V10", "make=GMC&model=K15", "make=Chevrolet&model=K20", "make=GMC&model=V1500"]:
    try:
        s = urllib.request.urlopen(f"https://www.hagerty.com/marketplace/search?{q}", timeout=15).read().decode("utf-8", errors="ignore")
        links = sorted(set(re.findall(r'href="(/marketplace/(?:auction|classified)/[^"]+)"', s)))
        print(f"  {q}: {len(links)} links")
        for l in links:
            u = "https://www.hagerty.com" + l
            print(f"    [{'SEEN' if is_seen(u) else 'NEW '}] {u}")
    except Exception as e:
        print(f"  {q}: ERR {e}")

print("\n=== 2. CHECK listings.json FOR GR AUTO, CC.COM, CCD ===")
with open("/workspace/k10-dashboard/listings.json") as f:
    ldb = json.load(f)
all_l = ldb["listings"] + ldb["removed"]
for label, yr, pr_min, pr_max, kw in [
    ("CC 1983 K10 $49,995", 1983, 49000, 51000, "6.0"),
    ("CC 1986 K10 $29,999", 1986, 29000, 31000, "29999"),
    ("GR 1986 LS $34,900", 1986, 34000, 36000, "34900"),
    ("GR 1986 Heavy Metal $39,900", 1986, 39000, 41000, "39900"),
    ("GR 1981 $26,900", 1981, 26000, 28000, "26900"),
    ("GR 1977 $29,900", 1977, 29000, 31000, "29900"),
    ("CCD 1973 GMC 2500 $38,999", 1973, 35000, 42000, "gmc"),
]:
    hits = [l for l in all_l if l.get("year") == yr and l.get("price") and pr_min <= l.get("price") <= pr_max]
    print(f"  {label}: {[(h['id'], h['make'], h['model'], h['price'], h.get('source'), h.get('url')) for h in hits[:4]]}")

print("\n=== 3. EXTRACT IMAGES FOR CL RAMONA 1973 K10 & FOURBIE 1983 C20 4x4 ===")
for name, url in [
    ("cl_ramona", "https://www.craigslist.org/view/d/ramona-1973-chevrolet-k10-4x4/vXNwGovb719Q7nEvUHY21t"),
    ("fourbie_c20", "https://www.fourbieexchange.com/listing/1983-chevrolet-c20-scottsdale-4x4-conversion"),
]:
    try:
        s = urllib.request.urlopen(url, timeout=15).read().decode("utf-8", errors="ignore")
        if name == "cl_ramona":
            imgs = list(dict.fromkeys(re.findall(r'https://images\.craigslist\.org/[A-Za-z0-9_]+_600x450\.jpg', s)))
            # also check 1200x900
            imgs1200 = list(dict.fromkeys(re.findall(r'https://images\.craigslist\.org/[A-Za-z0-9_]+_1200x900\.jpg', s)))
            print(f"  {name}: {len(imgs1200)} 1200x900 imgs, {len(imgs)} 600x450 imgs")
            print("   ", (imgs1200 or imgs)[:15])
        else:
            imgs = list(dict.fromkeys(re.findall(r'https://(?:www\.)?fourbieexchange\.com/storage/uploads/9291/[^"\'\s<>]+\.(?:webp|jpg|jpeg|png)', s)))
            print(f"  {name}: {len(imgs)} imgs")
            print("   ", imgs[:15])
    except Exception as e:
        print(f"  {name}: ERR {e}")
