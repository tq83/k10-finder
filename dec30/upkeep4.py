from common import *
from bs4 import BeautifulSoup
for l in db["listings"]:
 i=l["id"];host=(urlparse(l["url"]).hostname or "").removeprefix("www.")
 p=D+"/pages/"+i+".html"
 if not os.path.exists(p):continue
 s=open(p).read()
 if host in ("classiccars.com","barrett-jackson.com"):continue
 soup=BeautifulSoup(s,"html.parser")
 t=text(s)
 # extract host-specific indicators
 if host=="classiccardeals.com":
   h=soup.find("h1")
   # print text immediately following second occurrence? 
   ht=h.get_text(" ",strip=True) if h else ""
   ps=[m.start() for m in re.finditer(re.escape(ht),t)] if ht else [0]
   idx=ps[0]
   seg=t[idx:idx+220]
   m=re.search(r"(?:Asking Price|Price|\$)\s*.{0,0}",seg)
   # availability classes
   badges=list(dict.fromkeys(re.sub(r"\s+"," ",e.get_text(" ",strip=True)) for e in soup.select('[class*=status],[class*=sold],[class*=pending],[class*=badge]') if e.get_text(strip=True)))
   print(i,"CCD",l.get("price"),"|",seg[:180],"|badges",badges[:4])
 elif host=="craigslist.org":
   print(i,"CL",l.get("price"),"|",[x.get_text(" ",strip=True) for x in soup.select(".price")],"|",soup.title.get_text(strip=True) if soup.title else "", "| body",bool(soup.select_one("#postingbody")))
 elif host in ("hagerty.com","carsforsale.com","fourbieexchange.com","dmgautoabq.com","birdimportstx.com","grautogallery.com","streetsideclassics.com"):
   h=soup.find("h1");ht=h.get_text(" ",strip=True) if h else ""
   idx=max(0,t.find(ht)) if ht else 0
   print(i,host,l.get("price"),"|",t[idx:idx+300])
