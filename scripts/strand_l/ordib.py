# every ordinal (any, incl. first..third) + cruzada standing within 130 chars of an Iberian campaign name
import json,re,hv
from harvrx import st
P=json.load(open('/home/user/w/pool.json'));H=hv.load()
O=r'(?:primer[ao]?|segund[ao]|tercer[ao]?|[qc]uart[ao]|quint[ao]|se[xs]t[ao]|se[pt]*im[ao]|octav[ao]|noven[ao]|decim[ao])\W{1,3}(?:gran |santa |verdadera |autentica )?cru[zc]ad[ao]\b'
IB=r'navas|almohad|granada|barbastro|almeria|covadonga|pelayo|toledo|reconquista|zaragoza|lepanto|mallorca|tortosa|tarragona|las cruces de espana|espanola'
out=[]
def scan(i,y,t,c,txt,src):
    s=st(txt)
    for m in re.finditer(O,s):
        a,b=max(0,m.start()-60),min(len(s),m.end()+75)
        if re.search(IB,s[a:b]) :out.append((y or 0,src,i,t[:26],c[:14],re.sub(r'\s+',' ',txt[a:b]) if len(s)==len(txt) else s[a:b]))
for i,r in H.items():
    for g,p,t in r['win']:
        scan(i,hv.yr(i),str(hv.U[i].get('title')),str(hv.U[i].get('creator') or ''),t,'ia')
for i,p in P.items():
    if p['lang'] not in('es','ca','gl'):continue
    for d in p['descs']:scan(i,p['y'],p['title'],p['creator'],d,'gb')
if __name__=='__main__':
    seen=set();n=0
    for o in sorted(set(out)):
        k=(o[2],o[5][30:70])
        if k in seen or o[5][40:80] in seen:continue
        seen.add(k);seen.add(o[5][40:80]);n+=1
        print(o[0],o[2][:22],o[3],'|',o[4],'|',o[5])
    print(n)
