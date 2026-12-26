import re, html
def textify(s):
    s=re.sub(r"<script[\s\S]*?</script>", " ", s, flags=re.I)
    s=re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s=re.sub(r"<[^>]+>", " ", s)
    s=html.unescape(s)
    s=re.sub(r"\s+", " ", s)
    return s
for f in ["cc_1861684.html","cc_2145964.html","cc_2006250.html","cc_1923572.html"]:
    s=open("/workspace/k10-dashboard/dec26/"+f, errors="ignore").read()
    t=textify(s)
    print("\n====", f)
    i=t.find("Vehicle Description")
    print(t[i:i+1800])
    j=t.find("Vehicle Details")
    print("---DETAILS---")
    print(t[j:j+700])
    for term in ["4x4","4WD","4-wheel","four-wheel","4 wheel","2WD","two-wheel","K1500","V1500","C1500"]:
        if re.search(term, t, re.I):
            print(" mentions", term)
