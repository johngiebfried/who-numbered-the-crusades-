import json,sys,re
from harvrx import st
from dg import ordn,OX,TOT,PER,KEY
P=json.load(open('../pool.json'));S={}
for f in ('../scan_e.jsonl','../scan.jsonl'):
    for l in open(f):r=json.loads(l);S.setdefault(r['id'],{}).update(r['r'])
def y(i):return int(P.get(i,{}).get('y') or 0)
def lines(i,W=120):
    G={};T=[];X=[]
    for k,v in S[i].items():
        for pg,n,s in v[1]:
            s=s or '';q=st(s)
            if len(q)!=len(s):s=s.ljust(len(q))
            for m in OX.finditer(q):
                o=ordn(None,m.group())
                if o is None:continue
                sc={kk:len(re.findall(rx,q)) for kk,rx in KEY.items()};b='/'.join([kk for kk,v2 in sorted(sc.items(),key=lambda x:-x[1]) if v2][:3])
                G.setdefault(o,{}).setdefault(pg,(b,s[max(0,m.start()-W//3):m.end()+W*2//3]))
            for m in TOT.finditer(q):T.append((pg,s[max(0,m.start()-70):m.end()+80]))
            for m in PER.finditer(q):X.append((pg,s[max(0,m.start()-80):m.end()+100]))
    return G,T,X
if __name__=='__main__':
    a,b,o=map(int,sys.argv[1:4])
    for i in sorted(S,key=y):
        if not a<=y(i)<=b:continue
        G,T,X=lines(i)
        if not (G or T or X):continue
        p=P.get(i,{});print('#',y(i),i,p.get('lang'),p.get('title','')[:50],'|',p.get('creator','')[:20])
        for n in sorted(G,key=str):
            for pg,(bb,x) in list(G[n].items())[:o]:print(f'  {n} [{bb}] {pg} {x}')
        for pg,x in T[:2]:print('  TOT',pg,x)
        for pg,x in X[:2]:print('  PER',pg,x)
