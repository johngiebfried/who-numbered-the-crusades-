# account zones: 3,000-character bins naming >=4 of 8 actors/places; nouns and ordinals inside them
import sys,re,json
from check_sources import ia_text as txt
from harv import low
from concurrent.futures import ProcessPoolExecutor
CUE=['dandol','zara|iadr|jadr','co[sf]+tantinop','ale[sf]+i|alexi','bald[uo]+[iv]','mon[tf]*ferr','120[1-4]|mcc','villar|villeard|(?<!\\w)folco|fulco|innocen']
N=re.compile(r'cro[csz]+i[aeo]t[ae](?!l)|(?<!in)cruciat[ae]');P=re.compile(r'cro[csz][ei]\s*[sf]e?[gi]|cruce\s*[sf]ig|cro[cs]iati')
O=re.compile(r'(?:quart[ao]|quint[ao]|(?<!\w)iv\.?[ªa]?|(?<!\w)v\.|(?<!\w)[45][.ªa]{1,2})\s{0,2}(?:\w+ )?cro[cs]iat|cro[cs]iata\W{1,3}(?:quart|quint|iv)')
def one(i):
    try:T=txt(i)
    except Exception as e:return i,None,str(e)[:60]
    s=low(T);L=3000;z=[k for k in range(0,len(s),L) if sum(bool(re.search(c,s[k:k+L])) for c in CUE)>=4]
    zs=set(z);inz=lambda p:(p//L)*L in zs
    n=sum(inz(m.start()) for m in N.finditer(s));p=sum(inz(m.start()) for m in P.finditer(s))
    o=[(round(m.start()/len(s),4),T[max(0,m.start()-70):m.end()+45] if len(T)==len(s) else s[max(0,m.start()-70):m.end()+45]) for m in O.finditer(s)]
    return i,dict(len=len(s),zones=len(z),span=[round(z[0]/len(s),3),round(z[-1]/len(s),3)] if z else [],noun=n,people=p,ord=o[:12]),''
if __name__=='__main__':
    ids=[l.strip() for l in open(sys.argv[1])]
    with ProcessPoolExecutor(4) as ex:
        json.dump({a:(b,c) for a,b,c in ex.map(one,ids)},open(sys.argv[2],'w'))
