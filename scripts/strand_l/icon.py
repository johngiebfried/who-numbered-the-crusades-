import json,re,hv
from harvrx import st
from ev import key
P=json.load(open('/home/user/w/pool.json'));H=hv.load()
X=re.compile(r'(?:perpetua|continua|constante|permanente|incesante|larga|eterna|secular|inacabable|interminable|unica|gran) cru[zc]ada|cru[zc]ada (?:perpetua|continua|constante|permanente|incesante|secular|eterna|sin fin|de occidente|occidental|de siglos|de (?:los )?(?:siete|ocho|7|8) siglos|que duro|multisecular|interrumpida)|(?:siete|ocho|varios|tantos|7|8) siglos de cru[zc]ada|cru[zc]ada[^.]{0,30}(?:siete|ocho|7|8) (?:largos )?siglos')
IB=re.compile(r'espan|moro|reconquista|penins|arabe|sarracen|musulm|infiel|castell|mahom|islam|pelayo')
out={}
def add(i,y,t,c,txt,src,lvl):
    s=st(txt)
    if len(s)!=len(txt):return
    for m in X.finditer(s):
        a,b=max(0,m.start()-85),m.end()+85
        if IB.search(s[a:b]):
            out.setdefault(key(t,c,y),(y or 0,i,t[:24],c[:14],src,re.sub(r'\s+',' ',txt[a:b]),m.group()));return
for i,r in H.items():
    for g,p,t in r['win']:add(i,hv.yr(i),str(hv.U[i].get('title')),str(hv.U[i].get('creator') or ''),t,'ia','full')
for i,p in P.items():
    if p['lang'] not in('es','ca','gl'):continue
    for d in p['descs']:add(i,p['y'],p['title'],p['creator'],d,'gb','desc')
if __name__=='__main__':
    seen=set()
    for o in sorted(out.values()):
        k=re.sub(r'\W','',o[5][60:110])
        if k in seen:continue
        seen.add(k);print(o[0],o[1][:26],o[2],'|',o[3],'|',o[5])
    print(len(out))
