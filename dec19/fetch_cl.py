import urllib.request, urllib.parse, json, re, time
from concurrent.futures import ThreadPoolExecutor

regions = [
    ("phoenix", "Phoenix"),
    ("tucson", "Tucson"),
    ("flagstaff", "Flagstaff"),
    ("prescott", "Prescott"),
    ("mohave", "Mohave"),
    ("yuma", "Yuma"),
    ("sierravista", "Sierra Vista"),
    ("lasvegas", "Las Vegas"),
    ("albuquerque", "Albuquerque"),
    ("elpaso", "El Paso"),
    ("losangeles", "Los Angeles"),
    ("inlandempire", "Inland Empire"),
    ("sandiego", "San Diego"),
    ("bakersfield", "Bakersfield"),
    ("denver", "Denver"),
    ("saltlakecity", "Salt Lake City"),
]

queries = ["k10", "k15", "k1500", "v10", "k20"]

def fetch_cl(args):
    sub, name, q = args
    url = f"https://{sub}.craigslist.org/search/cta?query={urllib.parse.quote(q)}&min_price=15000&max_price=60000&min_auto_year=1967&max_auto_year=1987"
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=15) as r:
            html = r.read().decode("utf-8", errors="ignore")
            # Extract static search result links & titles
            items = re.findall(r'<li class="cl-static-search-result" title="([^"]+)".*?<a href="([^"]+)".*?<div class="price">([^<]*)</div>', html, re.S)
            return (sub, q, r.status, items)
    except Exception as e:
        return (sub, q, str(e), [])

tasks = [(sub, name, q) for sub, name in regions for q in queries]
results = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for res in ex.map(fetch_cl, tasks):
        results.append(res)

# Load seen
with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen = set(line.strip().rstrip('/').lower() for line in f if line.strip())

all_items = {}
errors = []
for sub, q, status, items in results:
    if status != 200:
        errors.append((sub, q, status))
    for title, href, price in items:
        norm = href.strip().rstrip('/').lower()
        if norm not in all_items:
            all_items[norm] = {"sub": sub, "q": q, "title": title, "url": href, "price": price, "seen": norm in seen}

with open("/workspace/k10-dashboard/dec19/cl_results.json", "w") as f:
    json.dump({"errors": errors, "items": list(all_items.values())}, f, indent=2)

print(f"CL total unique items: {len(all_items)}, errors: {len(errors)}")
unseen = [x for x in all_items.values() if not x["seen"]]
print(f"CL unseen items: {len(unseen)}")
for x in unseen:
    print(f"  [{x['sub']}] {x['price']} | {x['title']} | {x['url']}")
