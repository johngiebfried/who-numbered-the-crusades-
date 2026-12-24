# search whole pre-1760 texts; usage early.py k n
import gzip,glob,re,hv,sys
from harvrx import st
k,n=int(sys.argv[1]),int(sys.argv[2])
CR=r'(?:cru[zcsç]{1,2}ad[ao]s?|guerras? [sf]a(?:n|c)t[ao]s?|guerras? [sf]agrad[ao]s?|jornadas? (?:de |a )?(?:la )?tierra [sf]a[nc]c?t[ao]|jornadas? (?:de |a )?[vu]ltramar|pa[sf][sf]ages?|conqui[sf]tas? de (?:la )?(?:tierra|vltramar|ultramar|hieru|jeru|ieru))'
ORD=r'(?:primer[ao]|[sf]egund[ao]|tercer[ao]|[qc]uart[ao]|quint[ao]|[sf]e[xs]t[ao]|[sf]e[pt]{1,2}im[ao]|o[ct]{1,2}au[ao]|octav[ao]|(?:dos|tres|quatro|cinco|[sf]eis|[sf]iete|ocho) )'
R1=re.compile(ORD+r'(?:\W+\w+){0,3}?\W+'+CR+'|'+CR+r'(?:\W+\w+){0,2}?\W+'+ORD)
R2=re.compile(CR)
A=re.compile(r'contin[ou]|perpetu|todas las guerras|[sf]iglos|[sf]emejan|mi[sf]m[ao] genero|del mismo|exemplo|e[sf]cu[sf]a|dentro de|en [sf]u ca[sf]a|en nue[sf]tra ca[sf]a|no (?:fue|fueron|pa[sf]aron|pudieron|tuvieron|quisieron)|enemigos.{0,20}ca[sf]a|bastante|ha[rz]ta guerra')
B=re.compile(r'[ijh]{1,2}[ei]e?ru[sf]a|tierra [sf]a[nc]|[vu]ltramar|[vu]rbano|orient|leuante|levante')
D=re.compile(r'e[sf]pa[nñ]|moros|granada|toledo|aragon|ca[sf]till|navarr|nauarr')
TB=str.maketrans('áàâäéèêëíìîïóòôöúùûüñçſÁÉÍÓÚÑÇ','aaaaeeeeiiiioooouuuuncsaeiounc')
NB=re.compile(r'bula|bulla|comi[sf]+ari|[sf]ub[sf]idio|e[xs]cu[sf]ad[oa]|plaza|calle|pared|predicacion de la [sf]anta cruz')
for p in sorted(glob.glob('../early/*.gz'))[k::n]:
    i=p[9:-3];t=gzip.open(p,'rt').read();t=re.sub(r'\s+',' ',t);T=len(t)
    s=t.translate(TB).lower()
    c=d=0;last=-9999
    for m in R2.finditer(s):
        w=s[max(0,m.start()-45):m.end()+35]
        if c<5 and R1.search(w):
            q=s[max(0,m.start()-140):m.end()+130]
            if (B.search(q) or D.search(q)) and not NB.search(q):
                c+=1;print('N',hv.yr(i),i,round(m.start()/T,4),q,flush=True)
        if d<6 and m.start()-last>600:
            q=s[max(0,m.start()-260):m.end()+260]
            if A.search(q) and B.search(q) and D.search(q):
                d+=1;last=m.start();print('C',hv.yr(i),i,round(m.start()/T,4),q,flush=True)
