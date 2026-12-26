import urllib.request, urllib.error, sys
from concurrent.futures import ThreadPoolExecutor
OUT = "/workspace/k10-dashboard/dec26"
urls = {
    "bat_auctions": "https://bringatrailer.com/auctions/",
    "bat_ck_73_91": "https://bringatrailer.com/chevrolet/ck-1973-1991/",
    "bat_ck_67_72": "https://bringatrailer.com/chevrolet/ck-1967-1972/",
    "bat_gmc_73_91": "https://bringatrailer.com/gmc/ck-1973-1991/",
    "bat_gmc_67_72": "https://bringatrailer.com/gmc/ck-1967-1972/",
    "cc_k10": "https://classiccars.com/listings/find/1973-1987/chevrolet/k10?sort=newest",
    "cc_k10_all": "https://classiccars.com/listings/find/chevrolet/k10?sort=newest",
    "cc_gmc": "https://classiccars.com/listings/find/1973-1987/gmc/k1500?sort=newest",
    "hag_k10": "https://www.hagerty.com/marketplace/search?make=Chevrolet&model=K10",
    "hag_gmc": "https://www.hagerty.com/marketplace/search?make=GMC&model=K1500",
    "bj": "https://www.barrett-jackson.com/auctions",
    "bjsc": "https://www.barrett-jackson.com/2027-scottsdale/docket",
}
def fetch(item):
    name, url = item
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode("utf-8", errors="ignore")
            open(f"{OUT}/{name}.html", "w").write(body)
            return (name, r.status, len(body), r.geturl())
    except urllib.error.HTTPError as e:
        try:
            b = e.read().decode("utf-8", errors="ignore")
            open(f"{OUT}/{name}.err.html", "w").write(b)
        except Exception:
            pass
        return (name, f"HTTP {e.code}", 0, url)
    except Exception as e:
        return (name, str(e)[:120], 0, url)
with ThreadPoolExecutor(max_workers=8) as ex:
    for res in ex.map(fetch, urls.items()):
        print(f"{res[0]:16s} | {str(res[1]):20s} | {res[2]:>9} | {res[3]}")
