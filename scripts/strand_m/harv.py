import urllib.parse,urllib.error,json,sys,gzip,re,unicodedata,os,time,threading,urllib.request,html
from concurrent.futures import ThreadPoolExecutor as T
def st(s):
    return ''.join(c if ord(c)<128 else ((unicodedata.normalize('NFKD',c)[0]) if c!='ſ' else 's') for c in s).lower()
def low(s):
    r=st(s); return r if len(r)==len(s) else ''.join((st(c)+' ')[0] for c in s)
ORD=r'(?:prim[aoe]e?|[sf]econd[aoe]e?|[sf]ecund[aoe]e?|ter[zt]i?[aoe]e?|[qg]uart[aoe]e?|quint[aoe]e?|[sf]e(?:[sfx]|xs)t[aoe]e?|[sf]e(?:tt|pt)im[aoe]e?|ott?av[ao]|o[cç]t?av[aoe]e?|non[ao]|decim[ao]|ultim[aoe]e?)'
CRO=r'(?:cro[cs]i?[aà]?t[aeio]|cro[sz]ad[ae]|cruciat[aeiou]\w{0,2}|cruce ?[sf]ignat\w+|croce ?[sf]egnat\w+|croi?[sz]ad\w)'
CR=re.compile(r'(?<!\w)(?:cro[cs][ij]at[ae]|cro[cs]iat[aei]|cro[sz]ad[ae]|croxad\w|cruciat(?:a|ae|am|arum|as|is|e))(?!\w)')
CI=re.compile(r'(?<!\w)(?:cro[cs][ij]ati|cruciati|cruciatorum|croce ?[sf]egnat[io]|croc?e[sf]ignat[io]|cruce ?[sf]ignat\w+)(?!\w)')
NU=re.compile(rf'(?<!\w)(?:{ORD}|[1-9] ?[.ªºa]{{0,3}}|(?:i{{1,3}}|iv|vi{{0,3}}|ix)[.ªa]{{0,2}})\W{{0,4}}(?:(?:e|ed|et|gran|grande|santa|gener\w+|famosa|solenne|detta|sacra|cos.? detta|\w+) )?cro[cs][ij]a?t[ae](?!\w)|cro[cs]iat[ae]\W{{0,3}}(?:{ORD}|(?:i{{1,3}}|iv|vi{{0,3}}|ix)(?!\w))|(?:tre|quattro|cinque|[sf]ei|[sf]ette|otto|nove|dieci|[4-9]) (?:\w+ )?cro[cs]iate|{ORD} cruciat[aeiou]\w{{0,2}}|cruciat[aeiou]\w{{0,2}} {ORD}')
DA=re.compile(r'dand[ou]l')
CP=re.compile(r'(?:con?[sf]tan?tinop|ko[sf]tant|bi[sz]an[tz])')
YR=re.compile(r'(?<!\d)120[1-4](?!\d)|baldo?[uv]in|bald\w{0,3}[iy]n|monferr|mon[tf]+errat|murzuf|murtzu|mir[tz]if|ale[sx]+io|jadra|iadra|(?<!\w)zara(?!\w)')
MI=re.compile(r'dom[ei]ni[cg]o? mi[ck]h?i?[ae]l|michi?el[ei]?\b|michael')
TY=re.compile(r'(?<!\w)(?:tiro|tyr\w{1,3}|[sf]oria|[sf]yria\w?|a[sf]calon\w*|iaffa|jaffa|ioppe\w?)(?!\w)')
TERM=dict(crociata=CR,crociati=CI,peregrini=re.compile(r'(?<!\w)(?:peregrin[ioe]\w{0,3}|pellegrin[io]|pelegrin[io])(?!\w)'),passaggio=re.compile(r'(?<!\w)(?:pa[sf]{1,2}ag\w+|pa[sfß]+agi\w*|pa[sf]+a[gz]o)(?!\w)'),acquisto=re.compile(r'(?<!\w)(?:acqui[sf]t\w+|aqui[sf]t\w+)(?!\w)'),conquista=re.compile(r'(?<!\w)conqui[sf]t\w+'),impresa=re.compile(r'(?<!\w)(?:impre[sf][aei]|imprexa)(?!\w)'),spedizione=re.compile(r'(?<!\w)e?[sf]pedi[tz]i?ion\w*|expedition\w*'),lega=re.compile(r'(?<!\w)(?:lega|collega[tz]\w+|fo?ede?r\w+|confedera\w+|[sf]ociet\w+)(?!\w)'),armata=re.compile(r'(?<!\w)(?:armata|cla[sf]{2}\w+|flotta|armada)(?!\w)'),terrasanta=re.compile(r'terra [sf]anta|[sf]ancta?m? terr|terra[me]? [sf]anct|terr[ae] [sf]anct|[gjh]i?eru[sf]a|luoghi [sf]anti|recupera\w+'),guerrasacra=re.compile(r'guerr[ae] [sf](?:acr|ant)[ae]|bell\w+ [sf]acr\w+|[sf]acr\w+ bell\w+|[sf]acr[ao] (?:lega|guerra|e[sf]pedi)|[sf]ant[ao] impre[sf]a|impre[sf]a [sf]ant'))
def get(i,u=None):
    fb=u is None
    u=u or f'https://archive.org/stream/{i}/{i}_djvu.txt'
    for k in range(3):
        try:
            b=urllib.request.urlopen(u,timeout=90).read().decode('utf8','replace');m=re.search(r'<pre>(.*?)</pre>',b,re.S);return html.unescape(m.group(1)) if m else ''
        except urllib.error.HTTPError as e:
            if e.code==404 and fb:
                try:
                    d=json.loads(urllib.request.urlopen(f'https://archive.org/metadata/{i}/files',timeout=60).read());n=[f['name'] for f in d.get('result',[]) if f['name'].endswith('_djvu.txt')]
                except Exception:n=[]
                return get(i,f'https://archive.org/stream/{i}/{urllib.parse.quote(n[0])}') if n else ''
            if e.code in(404,403,401):return ''
            time.sleep(4*(k+1))
        except Exception:time.sleep(4*(k+1))
    return None
def analyse(i,t):
    t=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',t);t=re.sub(r'\s+',' ',t);s=low(t);n=len(s)
    P=lambda rx:[m.start() for m in rx.finditer(s)]
    cr,ci=P(CR),P(CI);nu=[(m.start(),m.group()) for m in NU.finditer(s)]
    win=[]
    def add(ps,w,cap,tag):
        e=-1;c=0
        for p in ps:
            if p<e:continue
            e=p+w;win.append([tag,round(p/max(1,n),5),t[max(0,p-w):e]]);c+=1
            if c>=cap:break
    add([p for p,_ in nu],400,40,'num')
    da=P(DA);C=[]
    for p in da:
        q=s[max(0,p-1500):p+1500]
        if len(CP.findall(q))>=1 and len(set(YR.findall(q)))>=2:C.append(p)
    # merge into the account
    seg=[]
    for p in C:
        if seg and p-seg[-1][1]<6000:seg[-1][1]=p
        else:seg.append([p,p])
    acc=''.join(s[max(0,a-2500):b+2500] for a,b in seg)
    terms={k:len(rx.findall(acc)) for k,rx in TERM.items()}
    C1=[p for p in C if CR.search(s[max(0,p-1500):p+1500])]
    add(C1,900,6,'Ccro');
    if not C1:add(C,900,4,'C')
    mi=[p for p in P(TY) if MI.search(s[max(0,p-500):p+500]) and DA.search(s[max(0,p-20000):p+90000])]
    add([p for p in mi if CR.search(s[max(0,p-600):p+600])],600,3,'Mcro')
    if not any(w[0]=='Mcro' for w in win):add(mi,500,1,'M')
    return dict(id=i,len=n,cr=len(cr),ci=len(ci),nu=[g for _,g in nu][:60],cr1=[round(p/n,4) for p in cr[:3]],acc=len(acc),seg=[[round(a/n,4),round(b/n,4)] for a,b in sorted(seg,key=lambda x:x[0]-x[1])[:4]],terms=terms,mi=len(mi),win=win)
if __name__=='__main__':
    ids=[l.strip() for l in open(sys.argv[1]) if l.strip()];OUT=sys.argv[2];os.makedirs('txt',exist_ok=True)
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r=json.loads(l)
            if r['len']:done.add(r['id'])
    F=open(OUT,'a');LK=threading.Lock()
    def f(i):
        g=f'txt/{i}.gz'
        if os.path.exists(g):t=gzip.open(g,'rt').read()
        else:
            t=get(i)
            if t is None:return i,'fail'
            if re.search('dand[ou]l',t,re.I) or re.search(r'cro[cs]iat|cruciat',t,re.I):
                with gzip.open(g,'wt',compresslevel=3) as h:h.write(t)
        try:r=analyse(i,t)
        except Exception as e:return i,repr(e)
        with LK:F.write(json.dumps(r,ensure_ascii=False)+'\n');F.flush()
        return i,r['len']
    todo=[i for i in ids if i not in done];t0=time.time();c=0;bad=0;print(len(todo),flush=True)
    with T(10) as ex:
        for r in ex.map(f,todo):
            c+=1;bad+=isinstance(r[1],str)
            if isinstance(r[1],str):print(r,flush=True)
            if c%100==0:print(c,int(time.time()-t0),bad,flush=True)
    print('end',bad)
