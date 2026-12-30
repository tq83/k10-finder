from dupes import *
for term in ["307897","306254","306720","1GCEK14NXGJ174691","1GCEV14H1HJ148256","KE140S158538","Helena","Cammergalaxie","Holland","np208","NP208","6.2L Diesel"]:
 print("===",term)
 for line in seen_lines:
  if term.lower() in line.lower():print("seenfile",line[:250])
 for sec in ("listings","removed","comps"):
  for l in db[sec]:
   if term.lower() in json.dumps(l,ensure_ascii=False).lower():print(brief(sec,l)[:400])

print("\n=== similar candidates by year")
for sec in ("listings","removed","comps"):
 for l in db[sec]:
  b=json.dumps(l,ensure_ascii=False).lower()
  y=l.get("year")
  hit=False
  if y==1986 and re.search(r"\btan\b",b):hit=True
  if y==1987 and ("gateway" in b or ("red" in b and "v10" in b)):hit=True
  if y==1985 and "gmc" in b and "diesel" in b:hit=True
  if y==1970 and ("montana" in b or "black" in b):hit=True
  if hit:print(brief(sec,l)[:420])
