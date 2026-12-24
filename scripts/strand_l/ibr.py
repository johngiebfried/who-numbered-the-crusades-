import hv,re,sys
from ev import key
from harvrx import st
H=hv.load()
SP=[('navas',r'navas|1212|almohad|miramamolin'),('almeria',r'almeria'),('barbastro',r'barbastro'),('granada',r'granada'),('mallorca',r'mallorca|valencia'),('eastref',r'tierra santa|palestina|jerusal')]
def rows(a,b):
    seen=set()
    for i,r in sorted(H.items(),key=lambda x:hv.yr(x[0]) or 0):
        y=hv.yr(i)
        if not y or not a<=y<=b:continue
        k=key(str(hv.U[i].get('title')),str(hv.U[i].get('creator') or ''),y)
        W=[(p,re.sub(r'\s+',' ',t)) for g,p,t in r['win'] if g=='ib']
        best=None
        for n,rx in SP:
            for p,t in W:
                s=st(t)
                if len(s)!=len(t):continue
                for m in re.finditer(r'cru[zcs]ad[ao]s?',s):
                    c=s[max(0,m.start()-110):m.end()+110]
                    if re.search(rx,c) and not re.search(r'subsidio|escusado|comisari|bula|sumario|tribunal|consejo|maravedi|rentas',c):
                        q=(2 if re.search('primera|general|publico|predic|concedio|otorgo',c) else 1)
                        if not best or q>best[0] and n==best[1]:best=(q,n,p,t[max(0,m.start()-110):m.end()+110])
            if best:break
        if best and k not in seen:
            seen.add(k);yield y,i,str(hv.U[i].get('title'))[:28],str(hv.U[i].get('creator'))[:14],best
if __name__=='__main__':
    n=0
    for y,i,t,c,b in rows(*map(int,sys.argv[1:3])):
        n+=1;print(y,i[:30],t,'|',re.sub(r'[\[\]\']','',c),'|',b[1],b[2],'|',b[3])
    print(n)
