import re,sys,html,glob
def text(p):
  s=open(p,errors='ignore').read()
  if p.endswith('.md'): return s
  s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
  s=re.sub(r'<[^>]+>','\n',s)
  return html.unescape(s)
for p in sys.argv[1:]:
  lines=[l.strip() for l in text(p).split('\n') if l.strip()]
  print(f"\n===== {p} ({len(lines)} lines)")
  shown=set()
  for i,l in enumerate(lines):
    ctx=" | ".join(lines[max(0,i-2):i+4])
    if re.search(r'(?i)\b(k-?10|k-?15|k-?1500|k-?20|k-?25|k-?2500|v-?10|v-?1500|4x4|4wd|4×4)\b', ctx) and re.search(r'(19[6-8]\d)', ctx):
      if re.search(r'(?i)blazer|jimmy|suburban|bronco|jeep|dodge|ford|toyota', ctx) and not re.search(r'(?i)\bk-?1[05]\b|k1500|k-?20|v-?10', ctx): continue
      key=i//3
      if key in shown: continue
      shown.add(key)
      print("  L%d: %s" % (i, ctx[:300]))
