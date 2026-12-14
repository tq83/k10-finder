import re,html,sys
s=open(sys.argv[1],errors='ignore').read()
t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
print([t[max(0,m.start()-60):m.end()+10] for m in re.finditer(r'\$[\d,]{5,}',t) if 'Price=' not in s[:0]][:6])
print(re.findall(r'(?i)\b(sold|pending|no longer available)\b',t)[:5])
