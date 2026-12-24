import pickle,sys,collections,re
from ev import best,key
R=pickle.load(open('/home/user/w/ev.pkl','rb'))
G=collections.defaultdict(list)
for r in R.values():
    H=[n for n in r['ord'] if n!='ult' and n!=10]
    if H or r['tot']:G[key(r['t'],r['c'],r['y'])].append(r)
def code(r):
    o=best(r);s=[]
    for n in sorted(o,key=str):
        c,b=o[n];a=c[0][0]+(('/'+c[1][0]) if len(c)>1 and c[1][1]>c[0][1]*.6 else '') if c else '?'
        s.append(f"{n}={a}")
    t=collections.Counter(re.sub(r'\W+',' ',x[0]).split(' ')[0] for x in r['tot'])
    return ' '.join(s)+(' TOT:'+','.join(f'{k}' for k,v in t.most_common(3)) if t else '')
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]);n=0
    for k,L in sorted(G.items(),key=lambda kv:min(r['y'] or 9999 for r in kv[1])):
        y=min(r['y'] or 9999 for r in L)
        if not a<=y<=b:continue
        L.sort(key=lambda r:(-len(r['ord'])));c=code(L[0])
        H=[x for x in L[0]['ord'] if x not in('ult',10)]
        n+=1;print(y,L[0]['id'],L[0]['src'],'x%d'%len(L),L[0]['t'][:34],'|',re.sub(r'[\[\]\']','',L[0]['c'])[:16],'|',c)
    print(n)
