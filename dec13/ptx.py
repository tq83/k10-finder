import sys,re,html,subprocess
u=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else r'\$[\d,]{5,}'
s=subprocess.run(['curl','-sL','--max-time','40',u],capture_output=True,text=True,errors='ignore').stdout
t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))))
for m in list(re.finditer(pat,t))[:int(sys.argv[3]) if len(sys.argv)>3 else 8]: print('>>',t[max(0,m.start()-120):m.end()+80])
