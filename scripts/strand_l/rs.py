# review sheet: a b src ; prints machine guess + snippet for each ordinal>=4; I write overrides only
import sys,re,pickle
from rv import G,best
def top(c,b):
    return c[0][0] if c and c[0][1]>=1 else '?'
def items(src):
    for k,L in sorted(G.items(),key=lambda kv:min(r['y'] or 9999 for r in kv[1])):
        L=[r for r in L if r['src']==src]
        if not L:continue
        L.sort(key=lambda r:(-len(r['ord'])));yield L[0],len(L)
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]);src=sys.argv[3];n=0
    for r,k in items(src):
        if not a<=(r['y'] or 0)<=b:continue
        o=best(r);out=[]
        for q in sorted([x for x in o if x!='ult'and x!=10]):
            c,bb=o[q];t=re.sub(r'\s+',' ',bb[2]);out.append(f"  {q}={top(c,bb)}: {t[12:135]}")
        if r['tot'] and len(out)<2:out.append('  T: '+re.sub(r'\s+',' ',r['tot'][0][2])[30:180])
        n+=1;print(f"#{r['id']} {r['y']} {r['t'][:32]}|{re.sub(r'[^\w ]','',r['c'])[:14]}");print('\n'.join(out))
