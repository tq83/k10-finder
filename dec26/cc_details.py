import re, html, sys, os
def textify(s):
    s=re.sub(r"<script[\s\S]*?</script>", " ", s, flags=re.I)
    s=re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s=re.sub(r"<[^>]+>", " ", s)
    s=html.unescape(s)
    s=re.sub(r"\s+", " ", s)
    return s
files=sys.argv[1:]
for f in files:
    s=open(f, errors="ignore").read()
    t=textify(s)
    print("\n========", os.path.basename(f))
    # status words
    flags=[]
    for w in ["sold", "pending", "no longer available", "listing has been removed", "This listing is no longer"]:
        if re.search(w, t, re.I):
            flags.append(w)
    print("flags", flags)
    i=t.find("Vehicle Details")
    if i<0: i=t.find("Price:")
    print(t[max(0,i-200):i+1400] if i>=0 else t[:800])
