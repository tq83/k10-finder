import urllib.request, urllib.error, json, re, os
from concurrent.futures import ThreadPoolExecutor

OUT = "/workspace/k10-dashboard/dec18"

urls = {
    "bat_ck_73_91": "https://bringatrailer.com/chevrolet/ck-1973-1991/",
    "bat_ck_67_72": "https://bringatrailer.com/chevrolet/ck-1967-1972/",
    "bat_gmc_73_91": "https://bringatrailer.com/gmc/ck-1973-1991/",
    "bat_gmc_67_72": "https://bringatrailer.com/gmc/ck-1967-1972/",
    "bird": "https://www.birdimportstx.com/used-vehicles-boerne-tx",
    "bnb": "https://www.bnbautosales.com/inventory",
    "davis_sq": "https://www.davisautosales.com/square_body_inventory",
    "davis4x4": "https://www.davis4x4.com/custom-11",
    "downsouth": "https://downsouthindustriesllc.com/showroom/",
    "duc": "http://www.ducautocollection.com/inventory.html",
    "fourbie": "https://www.fourbieexchange.com/inventory?search=K10",
    "fourbie_home": "https://www.fourbieexchange.com",
    "pcclassic": "https://www.pcclassiccars.com/inventory",
    "sparkys": "https://sparkysmachines.com/our-cars/",
    "ccd": "https://classiccardeals.com/Page/Chevrolet-K10.aspx",
    "hagerty": "https://www.hagerty.com/marketplace/search?make=Chevrolet&model=K10",
    "classiccars": "https://classiccars.com/listings/find/1973-1987/chevrolet/k10",
    "bj_scottsdale": "https://www.barrett-jackson.com/scottsdale-2027/docket",
}

def fetch(item):
    name, url = item
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", errors="ignore")
            with open(f"{OUT}/{name}.html", "w") as f:
                f.write(body)
            return (name, r.status, len(body))
    except urllib.error.HTTPError as e:
        return (name, f"HTTP {e.code}", 0)
    except Exception as e:
        return (name, str(e), 0)

with ThreadPoolExecutor(max_workers=10) as ex:
    for res in ex.map(fetch, urls.items()):
        print(f"{res[0]:18s} | {str(res[1]):12s} | {res[2]} bytes")
