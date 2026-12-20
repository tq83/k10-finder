import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
OUT = "/workspace/k10-dashboard/dec19"
urls = {
    "bat_auctions": "https://bringatrailer.com/auctions/",
    "bat_ck_73_91": "https://bringatrailer.com/chevrolet/ck-1973-1991/",
    "bat_ck_67_72": "https://bringatrailer.com/chevrolet/ck-1967-1972/",
    "bat_gmc_73_91": "https://bringatrailer.com/gmc/ck-1973-1991/",
    "bat_gmc_67_72": "https://bringatrailer.com/gmc/ck-1967-1972/",
    "bat332": "https://bringatrailer.com/listing/1987-chevrolet-c-k-v10-pickup-44/",
    "bat333": "https://bringatrailer.com/listing/1971-chevrolet-k20-pickup-9/",
    "bat349": "https://bringatrailer.com/listing/1984-chevrolet-k10-pickup-25/",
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
    "sparkys_home": "https://sparkysmachines.com",
    "ccd": "https://classiccardeals.com/Page/Chevrolet-K10.aspx",
    "hagerty": "https://www.hagerty.com/marketplace/search?make=Chevrolet&model=K10",
    "classiccars": "https://classiccars.com/listings/find/1973-1987/chevrolet/k10",
    "bj_auctions": "https://www.barrett-jackson.com/auctions",
    "bj_scottsdale": "https://www.barrett-jackson.com/scottsdale-2027/docket",
    "unique": "https://www.uniqueclassiccars.com/inventory",
    "gateway": "https://www.gatewayclassiccars.com/vehicles",
    "vanguard": "https://www.vanguardmotorsales.com/inventory",
    "volo": "https://www.volocars.com/inventory",
    "streetside": "https://www.streetsideclassics.com/vehicles",
    "worldwide": "https://www.worldwidevintageautos.com/vehicles",
    "gr": "https://www.grautogallery.com/vehicles",
    "fastlane": "https://www.fastlanecars.com/vehicles",
    "canyon": "https://www.canyonstateclassics.com/",
}
def fetch(item):
    name, url = item
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read().decode("utf-8", errors="ignore")
            open(f"{OUT}/{name}.html", "w").write(body)
            return (name, r.status, len(body), r.geturl())
    except urllib.error.HTTPError as e:
        return (name, f"HTTP {e.code}", 0, url)
    except Exception as e:
        return (name, str(e)[:80], 0, url)
with ThreadPoolExecutor(max_workers=10) as ex:
    for res in ex.map(fetch, urls.items()):
        print(f"{res[0]:16s} | {str(res[1]):20s} | {res[2]:>9} | {res[3]}")
