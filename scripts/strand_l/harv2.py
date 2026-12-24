import json,sys,gzip,re,unicodedata,os,time,threading;from lib import *
from concurrent.futures import ThreadPoolExecutor as T
U=json.load(open(sys.argv[1]));OUT=sys.argv[2]
done=set()
if os.path.exists(OUT):
    for l in open(OUT):done.add(json.loads(l)['id'])
F=open(OUT,'a');LK=threading.Lock()
def st(s):
    return ''.join(c if len(c)==1 else c[0] for c in (unicodedata.normalize('NFD',ch)[0] if ord(ch)>127 else ch for ch in s)).lower()
ORDS='primer[ao]?|segund[ao]|tercer[ao]?|[qc]uart[ao]|quint[ao]|se[xs]t[ao]|se[pt]*im[ao]|octav[ao]|noven[ao]|non[ao]|decim[ao]|ultim[ao]'
CR=re.compile(r'cru[zcs]ad[ao]s?')
JO=re.compile(rf'(?:{ORDS})\W{{1,3}}(?:y \w+ )?(?:jornada|iornada|pa[sf]*a[gj]e|expedicion|[ef]xpedicion|guerra [sf]a|viage|viaje|pa[sf]*age)')
TS=re.compile(r'tierra[ -]*[sf]an[tc]*a|ultramar|h?ieru[sf]al|jeru[sf]al|palestina')
RE=re.compile(r're ?- ?conqui[sf]ta')
NU=re.compile(rf'(?:{ORDS}|\b[1-9] ?[.ªºa]{{0,3}}|\b[ivx]{{1,4}}[.ªa]{{0,2}})\W{{0,4}}(?:y \w+ )?(?:gran )?cru[zcs]ad|cru[zcs]ada\W{{0,3}}(?:{ORDS}|[ivx]+\b)|(?:tres|cuatro|quatro|cinco|seis|siete|ocho|nueve|diez|once|doce|[4-9]) (?:\w+ )?cru[zcs]adas')
def f(i):
    try:t=None;u=f'https://archive.org/stream/{i}/{i}_djvu.txt'
    except Exception:return
    for k in range(2):
        try:
            b=urllib.request.urlopen(u,timeout=100).read().decode('utf8','replace');m=re.search(r'<pre>(.*?)</pre>',b,re.S);t=html.unescape(m.group(1)) if m else '';break
        except urllib.error.HTTPError as e:
            if e.code in(404,403,401):t='';break
            time.sleep(4)
        except Exception as e:time.sleep(4)
    if t is None:
        return i,'fail'
    t=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',t);t=re.sub(r'\s+',' ',t);s=st(t);n=len(s)
    if len(t)!=n:s=s[:len(t)]
    cr=[m.start() for m in CR.finditer(s)];win=[]
    nums=[(m.start(),m.group()) for m in NU.finditer(s)]
    def add(ps,w,cap,tag):
        e=-1;c=0
        for p in ps:
            if p<e:continue
            a=max(0,p-w);e=p+w;win.append([tag,round(p/max(1,n),4),t[a:e+w//2]]);c+=1
            if c>=cap:break
    add([p for p,_ in nums],320,40,'num')
    tsn=[m.start() for m in JO.finditer(s) if TS.search(s[max(0,m.start()-300):m.start()+300])];add(tsn,260,15,'jor')
    IB=re.compile(r'navas|moro|sarracen|espan|reconquista|almohad|granada|barbastro|almeria|toledo')
    add([p for p in cr if IB.search(s[max(0,p-250):p+250])],260,40,'ib')
    add([m.start() for m in re.finditer(r'(perpetua|continua|constante|permanente|verdadera|incesante|larga|nuestra|eterna) cru[zcs]ada|cru[zcs]ada (perpetua|continua|constante|permanente|incesante|de occidente|espanola|nacional)|cru[zcs]ada\W.{0,40}siglos',s)],320,15,'per')
    r=dict(id=i,len=n,cr=len(cr),nn=len(nums),ts=len(TS.findall(s)),rec=len(RE.findall(s)),navas=s.count('navas de tolo'),nums=[g for _,g in nums][:80],win=win)
    with LK:F.write(json.dumps(r,ensure_ascii=False)+'\n');F.flush()
    return i,n
todo=[i for i in U if i not in done]
print(len(todo),flush=True);t0=time.time();c=0
with T(8) as ex:
    for r in ex.map(f,todo):
        c+=1
        if c%50==0:print(c,int(time.time()-t0),r,flush=True)
print('end')
