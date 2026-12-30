from common import *
from bs4 import BeautifulSoup
import sys

def cc(name):
 s=open(D+"/cands/"+name+".html").read()
 soup=BeautifulSoup(s,"html.parser")
 print("\n==========",name)
 for sc in soup.find_all("script",type="application/ld+json"):
  try:
   j=json.loads(sc.string or sc.get_text())
  except: continue
  def clean(o):
   if isinstance(o,dict):return {k:clean(v) for k,v in o.items() if k not in ("image","description","@context","logo")}
   if isinstance(o,list):return [clean(x) for x in o]
   return o
  print("LD",json.dumps(clean(j),ensure_ascii=False)[:1600])
 t=text(s)
 for pat in [r"Details.{0,900}",r"Mileage.{0,120}",r"Odometer.{0,120}",r"VIN.{0,80}",r"Stock.{0,60}",r"Drive ?train.{0,80}",r"\$\s?[\d,]{4,}.{0,40}"]:
  ms=list(dict.fromkeys(m.group(0) for m in re.finditer(pat,t,re.I)))[:5]
  print(pat,"=>",ms)
 return t

if __name__=="__main__":
 for n in sys.argv[1:]:cc(n)
