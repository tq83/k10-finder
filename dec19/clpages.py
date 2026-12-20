import urllib.request, re, html, json, sys
urls={
"bakers1987":"https://www.craigslist.org/view/d/bakersfield-1987-chevy-4x4-short-bed/d9UvqSVq26PMsyubqZScYb",
"la77k20":"https://www.craigslist.org/view/d/los-angeles-1977-chevy-k20/d4DYv2uugQReK1WSoq4TKr",
"camarillo77":"https://www.craigslist.org/view/d/camarillo-1977-chevy-x/p3qGXrfuNt5Rr11bmmGPvb",
"phx73":"https://www.craigslist.org/view/d/phoenix-square-body-chevy-silverado/3hqbHb5brDVKS6JBKQcVvZ",
"phx82":"https://www.craigslist.org/view/d/phoenix-1982-k10-4x4/mhGmVZgEKoxcMqEawaBR2e",
"fh81":"https://www.craigslist.org/view/d/fountain-hills-1981-chevrolet-short-bed/cujQTNvj4zEu37oSvydLEz",
"mesa85gmc":"https://www.craigslist.org/view/d/mesa-1985-gmc-sierra-1500-shortbed/gxz1ccMHBFM8Pv2V4MfmVr",
"tuc74":"https://www.craigslist.org/view/d/tucson-1974-silverado/13mcqjUETkcTeKyqoESihD",
"safford78":"https://www.craigslist.org/view/d/safford-1978-gmc-sierra-grande-k15/1cG1ZVM8fA6c148BiSvEHE",
}
for k,u in urls.items():
  try:
    r=urllib.request.urlopen(urllib.request.Request(u),timeout=20); s=r.read().decode('utf8','ignore')
  except Exception as e:
    print('==',k,'ERR',e); continue
  open(f'cl/{k}.html','w').write(s)
  title=re.search(r'<title>(.*?)</title>',s,re.S)
  price=re.search(r'<span class="price">([^<]*)',s)
  body=re.search(r'<section id="postingbody">(.*?)</section>',s,re.S)
  attrs=re.findall(r'<span class="labl">([^<]*)</span>\s*<span class="valu">([^<]*)</span>',s)
  attrs2=re.findall(r'<div class="attr[^"]*">(.*?)</div>\s*</div>',s,re.S)
  posted=re.findall(r'datetime="([^"]+)"',s)
  geo=re.search(r'data-latitude="([^"]+)" data-longitude="([^"]+)"',s)
  flags=[w for w in ['flagged for removal','This posting has been deleted','posting has expired'] if w in s]
  print('\n==',k,r.status,'|',html.unescape(title.group(1)).strip() if title else '', '|', price.group(1) if price else '', '| posted', posted[:2], '| geo', geo.groups() if geo else None, flags)
  print('  attrs:', [(a.strip(),b.strip()) for a,b in attrs])
  if body:
    b=html.unescape(re.sub(r'<[^>]+>',' ',body.group(1)))
    b=re.sub(r'\s+',' ',b).replace('QR Code Link to This Post','').strip()
    print('  body:', b[:1200])
