from parse_dealers import *
import glob

print("=== Davis broader inventory")
t=text(open(D+"/src/davis_inv.html").read())
for m in re.finditer(r"(.{0,120})(?:COMING SOON|Coming Soon)(.{0,160})",t):
 print(m.group(0)); 
print("davis inv counts",re.findall(r"\d+\s+Vehicles",t)[:4])
print("new davis links:")
for x in load("dealer_candidates.json"):
 if "davis" in x["url"] and not x["known"]:print(x["url"])

print("=== B&B")
for fn in ["bnb.html","bnb_trucks.html","bnb_inv.html","bnb_p2.html","bnb_p3.html","bnb_p4.html","bnb_p5.html"]:
 s=open(D+"/src/"+fn).read()
 soup=BeautifulSoup(s,"html.parser")
 seenu=set()
 for a in soup.find_all("a",href=True):
  u=urljoin("https://www.bnbautosales.com",a["href"])
  if u in seenu:continue
  seenu.add(u)
  if "/inventory/used-19" in u and re.search(r"used-19(?:6[7-9]|7\d|8[0-7])-(?:chevrolet|gmc)",u):
    if re.search(r"k-?10|k-?15|k1500|v10|v1500|4x4|4wd",u):
      print(fn,"SEEN" if norm(u) in seen else "NEW",u)

print("=== sparkys")
for line in open(D+"/wf_sparkys_cars.md"):
 if re.match(r"##\s",line):print(line.strip())

print("=== fourbie primary unseen")
for x in load("dealer_candidates.json"):
 u=x["url"]
 if "fourbieexchange" in u and not x["known"]:
  if re.search(r"(?:^|[-/])(?:k-?10|k-?15|k1500|v-?10|v1500|4x4|4wd)(?:-|/|$)",urlparse(u).path.lower()):
   pass

print("=== comps")
for c in sorted(db["comps"],key=lambda c:c.get("soldDate",""),reverse=True)[:25]:
 print(c.get("soldDate"),c.get("year"),c.get("trim"),c.get("soldPrice"),c.get("mileage"),c.get("source"))
