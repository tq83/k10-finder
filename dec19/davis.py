import re
def parse_davis(path):
    s = open(path, errors="ignore").read()
    out = {}
    for blk in s.split("<!-- Result Item -->")[1:]:
        t = re.search(r'class="result-item-title[^>]*>\s*<a href="([^"]+)">([^<]+)', blk)
        p = re.search(r'class="vehicle-age">([^<]*)', blk)
        st = re.search(r'Stock #:<br>\s*<strong>([^<]+)', blk)
        vin = re.search(r'data-vin="([^"]*)"', blk)
        mi = re.search(r'Miles:<br>\s*<strong>([^<]+)', blk)
        if st:
            u = t.group(1) if t else ""
            if u.startswith("/"): u = "https://www.davisautosales.com" + u
            out[st.group(1).strip()] = {"title": t.group(2).strip() if t else "","price": p.group(1).strip() if p else "","vin": vin.group(1).strip() if vin else "","miles": mi.group(1).strip() if mi else "","url": u, "coming": 'coming soon' in blk.lower() or 'sold' in blk.lower()}
    return out
import sys
def norm(u): return re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())
seen=set(norm(l) for l in open("/cursor/stores/store-09ad4dda-6de9-48f3-be97-f7716c356a6a/k10-seen-listings.txt") if l.strip())
d_now=parse_davis('davis_sq.html'); d_prev=parse_davis('../dec18/davis_sq.html')
print('now',len(d_now),'dec18',len(d_prev))
for k,v in sorted(d_now.items()):
  flag=''
  if k not in d_prev: flag='NEW_SINCE_DEC18'
  elif d_prev[k]['price']!=v['price']: flag=f"PRICE_CHG {d_prev[k]['price']} -> {v['price']}"
  print(f"  {k:8s} | {v['price']:14s} | {v['miles']:10s} | {v['title']} | {'SEEN' if norm(v['url']) in seen else 'UNSEEN'} {flag} | coming={v['coming']} | {v['url']}")
for k in d_prev:
  if k not in d_now: print('  GONE:',k,d_prev[k])
