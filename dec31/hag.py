from parse_dealers import *
import glob
for p in sorted(glob.glob(D+"/src/hag_*.html")):
 s=open(p).read()
 soup=BeautifulSoup(s,"html.parser")
 print("=====",os.path.basename(p),soup.title.get_text(strip=True) if soup.title else "")
 seenlinks=set()
 for a in soup.find_all("a",href=True):
  if "/marketplace/auction/" in a["href"] or "/marketplace/classified/" in a["href"]:
   u=urljoin("https://www.hagerty.com",a["href"])
   if norm(u) in seenlinks:continue
   seenlinks.add(norm(u))
   t=re.sub(r"\s+"," ",a.get_text(" ",strip=True))
   if re.search(r"19(?:6[7-9]|7\d|8[0-7])",u+t) and re.search(r"chev|gmc",u+t,re.I):
    print("SEEN" if norm(u) in seen else "NEW ",u.replace("https://www.hagerty.com",""),"|",t[:180])
 t=text(s)
 print("counts:",list(dict.fromkeys(m.group(0) for m in re.finditer(r"(?i)\d[\d,]*\s+(?:results|listings|vehicles)",t)))[:5],"links",len(seenlinks))
