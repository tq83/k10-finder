
import re, json, glob

# 1. Inspect saved wf_*.md files
for path in sorted(glob.glob("/workspace/k10-dashboard/dec31/wf_*.md")):
    name = path.split("/")[-1]
    if name in ("wf_davis_sq.md", "wf_unique.md", "wf_gateway.md", "wf_vanguard.md", "wf_volo.md", "wf_streetside.md"):
        continue
    md = open(path).read()
    has_sold = bool(re.search(r"\bsold\b", md, re.I))
    sold_ctx = [m.group(0) for m in re.finditer(r".{0,30}\bsold\b.{0,30}", md, re.I)][:3]
    prices = re.findall(r"\$[\d,]{5,7}", md)[:4]
    is_rwd = bool(re.search(r"Drivetrain\s+RWD|2WD|Rear Wheel Drive", md, re.I))
    is_4wd = bool(re.search(r"4x4|4WD|Four Wheel Drive|transfer case|K10|K-10|V10", md, re.I))
    imgs = re.findall(r"https://cdn\.dealeraccelerate\.com/[^\s)\]]+", md)
    print(f"=== {name} | sold={has_sold} {sold_ctx} | 4wd={is_4wd} rwd={is_rwd} | prices={prices} | imgs={len(imgs)} ===")
    # Print key lines
    for line in md.splitlines():
        if re.search(r"Stock|Engine|Transmission|Mileage|Odometer|Color|Drivetrain|Location|Offered at|Advertised Price|VIN|\$[\d,]{5}", line, re.I):
            print("  ", line.strip()[:120])

# 2. Check our candidates against listings.json for relists/cross-posts
db = json.load(open("/workspace/k10-dashboard/listings.json"))
all_db = db["listings"] + db["comps"] + db["removed"]

def find_dupes(year, keywords):
    matches = []
    for x in all_db:
        if x.get("year") != year: continue
        blob = json.dumps(x).lower()
        if any(k.lower() in blob for k in keywords):
            matches.append((x.get("id"), x.get("price"), x.get("location"), x.get("source"), x.get("url")))
    return matches

print("\n=== RELIST / CROSS-POST CHECK ===")
checks = [
    ("ww_11606 (1980 K10 Denver $31.9k)", 1980, ["denver", "worldwide", "mhm4400", "ckl14as154810", "lq9"]),
    ("ww_11633 (1969 GMC K10 Denver $25.9k)", 1969, ["denver", "worldwide", "wwva1976", "or95143"]),
    ("ww_11718 (1972 GMC K1500 Denver $39.9k)", 1972, ["denver", "worldwide", "ctp5816", "tke142b503878"]),
    ("ww_11755 (1972 GMC 1500 Denver $41.9k)", 1972, ["denver", "worldwide", "mhm4417", "tke142s504762"]),
    ("fb_85k10mi (1985 K10 Grand Rapids $22.9k)", 1985, ["grand rapids", "b6788", "1gcek14h1fs195464", "74,386", "74386"]),
    ("fb_85k10nc (1985 K10 Concord NC $29,495)", 1985, ["concord", "9578-atl", "streetside", "1,662", "1662"]),
    ("hag_74k10 (1974 K10 $31,984)", 1974, ["cky144f434929", "31984", "31,984"]),
    ("cl_tucson (1974 Silverado Tucson $26.5k)", 1974, ["tucson", "172,000", "172000"]),
    ("cl_ramona (1973 K10 Ramona CA $33k)", 1973, ["ramona", "np203", "rebuilt"]),
    ("unique_84k10 (1984 K10 Mankato $26.9k)", 1984, ["mankato", "9301", "36524", "36,524", "400 ci"]),
    ("unique_86k10 (1986 K10 Mankato $29.9k)", 1986, ["mankato", "7366"]),
    ("ss_phx_69 (1969 K10 Phoenix $44,995)", 1969, ["2174-phx", "phoenix", "stepside"]),
    ("ss_phx_84 (1984 K10 Phoenix $26,995)", 1984, ["1673-phx", "streetside"]),
    ("ss_phx_87 (1987 Silverado Phoenix $32,995)", 1987, ["1622-phx", "streetside"]),
    ("ss_phx_78 (1978 Silverado Phoenix $21,995)", 1978, ["1580-phx", "streetside"]),
    ("grauto_83k10 (1983 K10 $27.9k)", 1983, ["p6837", "grauto"]),
    ("grauto_84k10 (1984 K10 $24.9k)", 1984, ["b6726", "grauto"]),
]
for label, yr, kws in checks:
    m = find_dupes(yr, kws)
    if m:
        print(f"  MATCH for {label}:")
        for x in m[:4]: print("    ->", x)
