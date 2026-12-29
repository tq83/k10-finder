import urllib.request, urllib.error, re, json, html, gzip, subprocess, concurrent.futures, os
from urllib.parse import urlparse, urljoin
from collections import Counter

D = "/workspace/k10-dashboard/dec29"
db = json.load(open("/workspace/k10-dashboard/listings.json"))

def norm(u):
    try:
        u = html.unescape(u.strip())
        p = urlparse(u if "://" in u else "https://" + u)
        return (p.hostname or "").lower().removeprefix("www.") + p.path.rstrip("/").lower()
    except Exception:
        return u.strip().lower()

seen_lines = open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt").read().splitlines()
seen = set()
for line in seen_lines:
    m = re.search(r"https?://\S+", line)
    if m: seen.add(norm(m.group(0)))
for arr in (db.get("listings", []), db.get("comps", []), db.get("removed", [])):
    for x in arr:
        if x.get("url"): seen.add(norm(x["url"]))

def fetch(url, timeout=20, data=None, headers=None):
    try:
        req = urllib.request.Request(url, data=data, headers=headers or {})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            if raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            return r.status, r.geturl(), raw.decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        try: b = e.read().decode("utf-8", "ignore")[:3000]
        except Exception: b = ""
        return e.code, url, b
    except Exception as e:
        return 0, url, str(e)[:200]

def curl(url, timeout=20):
    import tempfile
    fd, tmp = tempfile.mkstemp(dir=D, suffix=".tmp")
    os.close(fd)
    try:
        p = subprocess.run(["curl", "-sL", "--compressed", "--max-time", str(timeout), "-o", tmp, "-w", "%{http_code}\n%{url_effective}", url], capture_output=True, text=True)
        lines = p.stdout.split("\n")
        st = int(lines[0]) if lines and lines[0].isdigit() else 0
        final = lines[1] if len(lines)>1 else url
        raw = open(tmp,"rb").read()
        if raw[:2] == b"\x1f\x8b":
            try: raw = gzip.decompress(raw)
            except Exception: pass
        return st, final, raw.decode("utf-8","ignore")
    finally:
        os.unlink(tmp)

def text(body):
    try:
        from bs4 import BeautifulSoup
        s = BeautifulSoup(body, "html.parser")
        for t in s(["script","style","noscript","svg"]): t.decompose()
        return re.sub(r"\s+", " ", s.get_text(" ", strip=True))
    except ImportError:
        body = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", body)
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))

def save(name, obj):
    json.dump(obj, open(os.path.join(D,name),"w"), indent=2)
def load(name):
    return json.load(open(os.path.join(D,name)))
