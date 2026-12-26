import re, html, os, glob
def textify(s):
    s=re.sub(r"<script[\s\S]*?</script>", " ", s, flags=re.I)
    s=re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s=re.sub(r"<[^>]+>", " ", s)
    s=html.unescape(s)
    s=re.sub(r"\s+", " ", s)
    return s
for f in sorted(glob.glob("/workspace/k10-dashboard/dec26/cc_*.html")):
    if not re.search(r"cc_\d+\.html$", f):
        continue
    s=open(f, errors="ignore").read()
    t=textify(s)
    title=(re.search(r"<title[^>]*>(.*?)</title>", s, re.S) or [None,""])[1]
    price=re.search(r"Price:\s*([^L]{0,40})", t)
    loc=re.search(r"Location:\s*(.*?)\s+Year:", t)
    drive=re.search(r"Drive Train:\s*([^A-Z]{0,40}|.{0,40})", t)
    odo=re.search(r"Odometer:\s*([^A-Za-z]{0,20})", t)
    sold="sold" if re.search(r"\bSOLD\b", t) else ""
    pending="pending" if re.search(r"pending", t, re.I) else ""
    gone="gone" if re.search(r"no longer available|has been sold|listing removed", t, re.I) else ""
    print(os.path.basename(f), "|", title.strip()[:70], "|", price.group(1).strip() if price else "NO PRICE", "|", loc.group(1).strip() if loc else "", "| odo", odo.group(1).strip() if odo else "", "|", sold, pending, gone)
    # 4x4 mention
    desc_i=t.find("Vehicle Description")
    snippet=t[desc_i:desc_i+280] if desc_i>=0 else ""
    print("   ", snippet[:280])
