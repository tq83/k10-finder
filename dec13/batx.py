import re,json,html,sys
for f in sys.argv[1:]:
    s=open(f,errors='ignore').read()
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
    print('=====',f)
    ti=re.search(r'<title>([^<]*)',s); print(html.unescape(ti.group(1)) if ti else '')
    for pat in [r'(Sold for USD \$[\d,]+ on [\d/]+)',r'(Bid to USD \$[\d,]+ on [\d/]+)',r'(Current Bid:?\s*USD \$[\d,]+)',r'(Lot #[\d,]+)',r'(Chassis: ?\S+)',r'(Location: ?[^|]{0,60})',r'(Seller: ?\S+)',r'(\d[\d,]* (?:Bids|bids))',r'([\d,]+ watchers)',r'(No Reserve)',r'(Private Party or Dealer: \w+)']:
        m=re.search(pat,t); print('  ',m.group(1) if m else '-')
    ts=re.search(r'data-until="(\d+)"',s) or re.search(r'"timestamp_end":(\d+)',s); print('  end ts',ts.group(1) if ts else '-')
    m=re.search(r'BAT_VMS_LISTING_DETAILS|"current_bid":(\d+)',s)
    ess=re.search(r'Listing Details(.{0,900})',t); print('  ESS:',ess.group(1)[:900] if ess else '')
    d=re.search(r'class="post-excerpt"[^>]*>(.*?)<script',s,re.S)
    if d: print('  DESC:',html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',d.group(1))))[:3500])
    m=re.search(r'data-gallery-items=(["\'])(.*?)\1',s,re.S)
    if m:
        g=[x['large']['url'].split('?')[0] for x in json.loads(html.unescape(m.group(2)))][:15]; print('  IMGS',len(g),json.dumps(g))
