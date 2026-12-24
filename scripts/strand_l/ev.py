# evidence table: every ordinal/total in every source, with machine guess of the referent from words nearest the ordinal
import json,re,collections,sys
from harvrx import st
from dg import ordn,OX,TOT
import hv,gs
P=json.load(open('/home/user/w/pool.json'))
W={'H6':[(r'enri[qc]ue vi\b|\b119[5678]\b|celestino',2)],
'C':[(r'constantinopla|dandolo|\b120[1-4]\b|\bzara\b|monferrat|montferrat|bizancio|villehard|murzu',2),(r'balduino|venecia|inocencio iii|foul[qc]|fulco|fulques|neuill',1)],
'D':[(r'andres|hungria|brien|\b12(?:17|18|19|20|21)\b|pelagio|honorio iii',2)],
'F':[(r'federico|\b122[789]\b|gregorio ix|excomulg',2)],
'B':[(r'teobaldo|tibaldo|thibau|navarra|cornualles|\b1239\b|\b124[012]\b',2)],
'L1':[(r'\b124[5-9]\b|\b125[0-4]\b|mansura|massura|mazura|aguas muertas|prisionero|rescate',2),(r'san luis|s\. luis|luis ix|egipto|damieta',1)],
'L2':[(r'tunez|\b12[67]\d\b|cartago|peste',2),(r'san luis|s\. luis|luis ix',.6)],
'CH':[(r'ninos|infantil',3)],'E1':[(r'godofredo|urbano ii|clermont|109[5-9]|ermitano',2)],'E2':[(r'conrado|114[4-9]|edesa|luis vii',2)],'E3':[(r'ricardo|barbarroja|felipe augusto|11[89]\d|saladino',2)]}
def guess(q,a,b):
    aft=q[b:b+170];m=OX.search(aft)
    aft=aft[:m.start()] if m and m.start()>12 else aft
    bef=q[max(0,a-55):a]
    s=collections.Counter()
    for k,L in W.items():
        for rx,w in L:
            for m in re.finditer(rx,aft):s[k]+=w*(1.6 if m.start()<70 else 1)
            for m in re.finditer(rx,bef):s[k]+=w*.35
    if s.get('D') and s.get('L1') and s['D']>=2:s['L1']*=.5
    r=s.most_common(2);return r
LOW=[(1,r'^primer'),(2,r'^segund'),(3,r'^tercer')]
def scan(txt):
    q=st(txt)
    if len(q)!=len(txt):txt=txt.ljust(len(q))
    for m in OX.finditer(q):
        n=ordn(None,m.group())
        if n is None:continue
        yield n,guess(q,m.start(),m.end()),txt[max(0,m.start()-30):m.end()+130]
def key(t,c,y):
    c=re.sub(r'[^a-z ]','',st(c));w=[x for x in c.split() if len(x)>3];t=re.sub(r'[^a-z ]','',st(t))
    return t[:18]+'|'+(max(w,key=len) if w else '')
def build():
    R={}
    def add(i,y,t,c,lang,src,pg,txt,lvl):
        r=R.setdefault(i,dict(id=i,y=y,t=t,c=c,lang=lang,src=src,ord=collections.defaultdict(list),tot=[]))
        for n,g,x in scan(txt):r['ord'][n].append((g,pg,x,lvl))
        q=st(txt)
        for m in TOT.finditer(q):r['tot'].append((m.group(),pg,txt[max(0,m.start()-70):m.end()+90],lvl))
    H=hv.load()
    for i,r in H.items():
        for tag,pos,t in r['win']:
            if tag=='num':add(i,hv.yr(i),str(hv.U[i].get('title')),str(hv.U[i].get('creator') or ''),'es','ia',pos,t,'full')
    for i,x in gs.S.items():
        p=P.get(i)
        if not p or p['lang'] not in('es','ca'):continue
        for k in('ord','ord2','tot'):
            for pg,_,s in x.get(k,[0,[]])[1] or []:add(i,p['y'],p['title'],p['creator'],p['lang'],'gb',pg,s or '','inv')
    for i,p in P.items():
        if p['lang'] not in('es','ca'):continue
        for d in p['descs']:add(i,p['y'],p['title'],p['creator'],p['lang'],'gb','',d,'desc')
    return R
def best(r):
    o={}
    for n,L in r['ord'].items():
        c=collections.Counter()
        for g,pg,x,l in L:
            if g:c[g[0][0]]+=g[0][1]
        L2=sorted(L,key=lambda z:-(z[0][0][1] if z[0] else 0))
        o[n]=(c.most_common(2),L2[0])
    return o
if __name__=='__main__':
    import pickle
    R=build();pickle.dump(R,open('/home/user/w/ev.pkl','wb'));print(len(R))
