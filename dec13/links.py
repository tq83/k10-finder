import re,sys,html
from urllib.parse import urljoin
sys.path.insert(0,'.')
from knownlib import norm,K
for f,base in [('d_birdimportstx_com_used_vehicles_boerne_t.html','https://www.birdimportstx.com/'),('d_bnbautosales_com_inventory.html','https://www.bnbautosales.com/'),('d_downsouthindustriesllc_com_showroom_.html','https://www.downsouthindustriesllc.com/'),('d_ducautocollection_com_inventory_html.html','https://www.ducautocollection.com/'),('d_fourbieexchange_com.html','https://www.fourbieexchange.com/'),('d_pcclassiccars_com_inventory.html','https://www.pcclassiccars.com/'),('d_sparkysmachines_com_our_cars_.html','https://www.sparkysmachines.com/')]:
    s=open(f,errors='ignore').read()
    hs=set()
    for h in re.findall(r'href="([^"#]+)"',s):
        u=urljoin(base,html.unescape(h))
        if re.search(r'(?i)19(6[7-9]|7\d|8[0-7])',u) and re.search(r'(?i)chev|gmc|k10|k-10|k15|k20|k5|blazer|sierra|c10|squarebody|pickup|truck',u): hs.add(u)
    # also VIN-like inventory links (PC)
    for h in re.findall(r'href="(/inventory/[A-Z0-9]{11,17})"',s): hs.add(urljoin(base,h))
    print('==',f,len(hs))
    for u in sorted(hs): print('  ','KNOWN' if norm(u) in K else 'NEW  ',u)
