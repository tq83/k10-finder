from common import *
import sys

def brief(sec,l):
 return f'{sec} {l.get("id","")} | {l.get("year")} {l.get("make","")} {l.get("model","")} {l.get("trim","")} | {l.get("price",l.get("lastPrice",l.get("soldPrice")))} | mi={l.get("mileage")} {l.get("mileageNote") or ""} | {l.get("location","")} | {l.get("url")} | {str(l.get("notes",""))[:220]} | {str(l.get("redFlags",""))[:150]}'

if __name__=="__main__":
 terms=sys.argv[1:]
 for term in terms:
  print("=== ",term)
  for line in seen_lines:
   if term.lower() in line.lower():print("seenfile:",line)
  for sec in ("listings","removed","comps"):
   for l in db[sec]:
    if term.lower() in json.dumps(l,ensure_ascii=False).lower():
      print(brief(sec,l))
