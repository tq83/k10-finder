import re,html,sys
def parse(f):
    s=open(f,errors='ignore').read()
    out={}
    for blk in s.split('<!-- Result Item -->')[1:]:
        t=re.search(r'class="result-item-title[^>]*>\s*<a href="([^"]+)">([^<]+)',blk)
        p=re.search(r'class="vehicle-age">([^<]*)',blk)
        st=re.search(r'Stock #:<br>\s*<strong>([^<]+)',blk)
        vin=re.search(r'data-vin="([^"]*)"',blk)
        mi=re.search(r'Miles:<br>\s*<strong>([^<]+)',blk)
        if st: out[st.group(1)]=(t.group(2).strip() if t else '',p.group(1).strip() if p else '',vin.group(1) if vin else '',mi.group(1) if mi else '',t.group(1) if t else '')
    return out
a=parse('d_davisautosales_com_square_body_inventory.html'); b=parse('../dec10/d_davisautosales_com_square_body_inventory.html')
print(len(a),len(b))
for k,v in sorted(a.items()):
    flag='' if k in b and b[k][1]==v[1] else ('NEW' if k not in b else f'CHG from {b[k][1]}')
    print(k,v[:4],flag)
for k in b:
    if k not in a: print('GONE',k,b[k][:4])
