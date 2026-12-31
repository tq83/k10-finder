from common import *
cur=load("cc_candidates.json")
prev=json.load(open("/workspace/k10-dashboard/dec30/cc_candidates.json"))
for i,x in cur.items():
 if i in prev:continue
 u=x["url"]
 if re.search(r"/19(?:6[7-9]|7\d|8[0-7])-(chevrolet|chevy|gmc)",u):
  print(i,"known" if x["known"] else "unseen",u,"|",html.unescape(x["text"])[:330])
print("gone",[(i,prev[i]["url"].split("/view/")[-1]) for i in prev if i not in cur and re.search(r"k-?10|k-?15|k1500|v-?10|sierra-1500",prev[i]["url"])])
