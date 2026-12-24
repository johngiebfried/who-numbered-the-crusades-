# digest of harvested works: one line per ordinal, with a machine guess at the referent
import sys,re,collections;from hv import *;from harvrx import st
KEY={'H6':r'enri[qc]ue vi\b|enrique 6|1195|1196|1197|celestino|rey(?:na)? de hungria.{0,30}marg','C':r'constantinopla|balduino|dandolo|120[1-4]\b|\bzara\b|venecian|monferrat|villehard','D':r'andres|hungria|brien|121[5-9]|pelagio|honorio','F':r'federico|122[7-9]','B':r'teobaldo|tibaldo|thibau|navarra|cornualles|1239|124[01]','L1':r'124[89]|125\d|mansura|massura|egipto|blanca|damieta','L2':r'tunez|127\d|cartago|clemente','CH':r'ninos'}
ON=[(4,r'cuart|quart|\biv\b|(?<!\d)4'),(5,r'quint|(?<![ivx])v\b|(?<!\d)5'),(6,r'se[xs]t|(?<![ivx])vi\b|(?<!\d)6'),(7,r'se[pt]*im|(?<![ivx])vii\b|(?<!\d)7'),(8,r'octav|\bviii\b|(?<!\d)8'),(9,r'noven|\bnona|\bix\b|(?<!\d)9'),(10,r'decim|(?<!\d)10'),('ult',r'ultim')]
OX=re.compile(r'(\w+\W{1,4}(?:y \w+ )?(?:gran )?cru[zcs]ada\w*|cru[zcs]ada\W{0,3}\w+)')
TOT=re.compile(r'(?:cuatro|quatro|cinco|seis|siete|ocho|nueve|diez|once|doce|[4-9]) (?:\w+ )?cru[zcs]adas')
PER=re.compile(r'(perpetua|continua|constante|permanente|verdadera|incesante|larga|nuestra|eterna) cru[zcs]ada|cru[zcs]ada (perpetua|continua|constante|permanente|incesante|de occidente|espanola|nacional)|cru[zcs]ada\W.{0,40}siglos')
def ordn(w,m):
    for n,rx in ON:
        if re.search(rx,m):return n
def digest(r,W=170,per=2,ib=2):
    G=collections.defaultdict(list);T=[];P=[];I=[]
    for tag,pos,t in r['win']:
        s=st(t)
        if len(s)!=len(t):t=t.ljust(len(s))
        if tag=='num':
            for m in OX.finditer(s):
                n=ordn(None,m.group())
                if n is None:continue
                c=s[max(0,m.start()-160):m.end()+260];sc={k:len(re.findall(rx,c)) for k,rx in KEY.items()};b=[k for k,v in sorted(sc.items(),key=lambda x:-x[1]) if v][:3]
                G[n].append((pos,'/'.join(b),t[max(0,m.start()-W//3):m.end()+W*2//3]))
            for m in TOT.finditer(s):T.append((pos,t[max(0,m.start()-90):m.end()+100]))
        for m in PER.finditer(s):
            x=(pos,t[max(0,m.start()-110):m.end()+120])
            if not any(abs(x[0]-y[0])<.0008 for y in P):P.append(x)
        if tag=='ib' and re.search(r'navas|reconquista|almohad|barbastro|almeria|granada',s):
            m=re.search(r'cru[zcs]ada',s[180:]);k=180+(m.start() if m else 0);I.append((pos,t[max(0,k-130):k+130]))
    return G,T,P,I
def show(r,W=170,per=2,ib=2,o=2,tot=3):
    G,T,P,I=digest(r,W);print('#',ti(r['id'],60),f"cr{r['cr']} rec{r['rec']} nav{r['navas']}")
    for n in sorted(G,key=str):
        for p,b,x in G[n][:o]:print(f'  {n} [{b}] @{p} {x}')
    for p,x in T[:tot]:print(f'  TOT @{p} {x}')
    for p,x in P[:per]:print(f'  PER @{p} {x}')
    for p,x in I[:ib]:print(f'  IB @{p} {x}')
if __name__=='__main__':
    y0,y1=int(sys.argv[1]),int(sys.argv[2]);R=load();mode=sys.argv[3] if len(sys.argv)>3 else 'num';seen=set()
    for r in sorted(R.values(),key=lambda r:yr(r['id'])):
        if not y0<=yr(r['id'])<=y1 or r['cr']==0:continue
        G,T,P,I=digest(r);h=[n for n in G]+T
        if mode=='num' and not h:continue
        if mode=='iber' and not P:continue
        if mode=='low' and (h or P or r['cr']<4):continue
        k=(r['len'],r['cr'])
        if k in seen:continue
        seen.add(k);show(r,*(int(x) for x in sys.argv[4:]))
