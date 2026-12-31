from common import *
from bs4 import BeautifulSoup
urls=[
"https://www.gatewayclassiccars.com/vehicles/det/2540/1971-chevrolet-cheyenne",
"https://www.gatewayclassiccars.com/vehicles/hou/3073/1984-chevrolet-c-k-pickup",
"https://www.gatewayclassiccars.com/vehicles/kcm/1470/1987-gmc-1500-sierra-classic",
"https://www.gatewayclassiccars.com/vehicles/mwk/1745/1971-chevrolet-c-k-cheyenne",
"https://www.gatewayclassiccars.com/vehicles/san/1153/1978-gmc-1500-heavy-half",
"https://www.gatewayclassiccars.com/vehicles/stl/10184/x",
"https://www.gatewayclassiccars.com/vehicles/stl/10160/1984-gmc-sierra",
"https://www.gatewayclassiccars.com/vehicles/tul/556/1977-chevrolet-silverado",
"https://www.gatewayclassiccars.com/vehicles/tul/813/1983-chevrolet-1500",
]
urls=[u for u in urls if not u.endswith("/x")]
urls += [u for u in load("gateway_rows.json") if norm(u) in seen]
def f(u):
 st,final,b=fetch(u)
 return u,st,final,b
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for u,st,final,b in ex.map(f,urls):
  print("=====",st,u,"known" if norm(u) in seen else "new")
  if st!=200: continue
  name="gw_"+u.split("/")[-2]
  open(D+"/cands/"+name+".html","w").write(b)
  soup=BeautifulSoup(b,"html.parser")
  desc=soup.find("meta",attrs={"name":"description"}) or soup.find("meta",attrs={"property":"og:description"})
  print("title:",soup.title.get_text(strip=True) if soup.title else "")
  if desc:print("meta:",desc.get("content"))
  t=text(b)
  prices=list(dict.fromkeys(re.findall(r"\$[\d,]{5,7}",t)))[:3]
  m=re.search(r"(?i)drive\s*(?:train|type)?.{0,60}",t)
  four=list(dict.fromkeys(x.group(0) for x in re.finditer(r".{0,60}(?:\b4x4\b|\b4WD\b|four.wheel.drive|4-wheel.drive|2WD|rear.wheel.drive|\bK-?10\b|transfer case).{0,60}",t,re.I)))[:5]
  print("prices",prices,"drive",m.group(0) if m else "","matches",four)
