import re, html, sys
def textify(s):
    s=re.sub(r"<script[\s\S]*?</script>", " ", s, flags=re.I)
    s=re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s=re.sub(r"<[^>]+>", " ", s)
    s=html.unescape(s)
    s=re.sub(r"\s+", " ", s)
    return s
for f in sys.argv[1:]:
    s=open(f, errors="ignore").read()
    t=textify(s)
    print("\n========", f, "len", len(s))
    print(t[:3500])
