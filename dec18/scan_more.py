import re, json, os, glob, subprocess
from concurrent.futures import ThreadPoolExecutor

OUT = "/workspace/k10-dashboard/dec18"
ASSETS = "/cursor/stores/user/grok-bot/agents/a90d5682-b7fb-459e-975b-d97f2a366439/assets"

with open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") as f:
    seen = set(re.sub(r'^https?://(www\.)?', '', line.strip().rstrip('/').lower()) for line in f if line.strip())

def norm(u):
    return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())

print("=== 1. ASSETS SCAN ===")
for p in sorted(glob.glob(f"{ASSETS}/*.txt")):
    txt = open(p, errors="ignore").read()
    m = re.search(r'Content from (\S+)', txt[:300])
    src = m.group(1) if m else os.path.basename(p)
    if not any(d in src for d in ["vanguard", "volo", "worldwide", "grautogallery", "classiccardeals"]):
        continue
    print(f"\n--- {src} ({len(txt)} chars) ---")
    lines = txt.splitlines()
    for i, line in enumerate(lines):
        if re.search(r'\b(K10|K-10|K15|K-15|K1500|K20|K-20|V10|V1500|4x4|4WD)\b', line, re.I):
            ctx = " | ".join(l.strip() for l in lines[max(0,i-3):min(len(lines),i+5)] if l.strip())
            if re.search(r'(?i)\b(chevrolet|chevy|gmc)\b', ctx) and re.search(r'\b19(6[7-9]|7[0-9]|8[0-7])\b', ctx):
                if re.search(r'(?i)\b(blazer|jimmy|suburban)\b', ctx) and not re.search(r'(?i)\b(k10|k-10|k15|k1500|k20|v10|pickup)\b', ctx):
                    continue
                print(f"  L{i}: {ctx[:260]}")

print("\n=== 2. FOURBIE EXCHANGE (pages 1..60) ===")
def go_fb(p):
    s = subprocess.run(['curl', '-sL', '--max-time', '25', f'https://www.fourbieexchange.com/listings?page={p}'], capture_output=True, text=True, errors='ignore').stdout
    return set(re.findall(r'https://www.fourbieexchange.com/listing/[^"\'\s<>]+', s))

allp = set()
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(go_fb, range(1, 61)):
        allp |= r
open(f"{OUT}/fourbie_links.txt", "w").write("\n".join(sorted(allp)))
old_fb = set(open("/workspace/k10-dashboard/dec17/fourbie_links.txt").read().split()) if os.path.exists("/workspace/k10-dashboard/dec17/fourbie_links.txt") else set()
print(f"Fourbie total={len(allp)}, new_since_dec17={len(allp - old_fb)}, gone_since_dec17={len(old_fb - allp)}")
for u in sorted(allp - old_fb):
    print(f"  NEW_FB [{'SEEN' if norm(u) in seen else 'UNSEEN'}] {u}")
for u in sorted(old_fb - allp):
    if any(k in u.lower() for k in ["chevrolet", "chevy", "gmc", "k10", "k15", "k20", "v10"]):
        print(f"  GONE_FB {u}")
