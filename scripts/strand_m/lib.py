"""Google Books / archive.org helpers with disk cache. Polite: global pacing, stops on refusal."""
import urllib.request,urllib.parse,urllib.error,re,html,json,hashlib,os,time,threading,subprocess
import xml.etree.ElementTree as ET
C=os.environ.get('STRAND_M_CACHE','.strand_m_cache');os.makedirs(C,exist_ok=True)
L=threading.Lock();last=[0.0];GAP=1.0;STOP=[False]
def get(u,binary=False,timeout=60,pace=True,tries=3):
    f=C+'/'+hashlib.sha1(u.encode()).hexdigest()
    if os.path.exists(f):
        b=open(f,'rb').read();return b if binary else dec(b)
    if STOP[0]: raise RuntimeError('stopped after refusal')
    for k in range(tries):
        if pace:
            with L:
                w=last[0]+GAP-time.time()
                if w>0:time.sleep(w)
                last[0]=time.time()
        try:
            b=urllib.request.urlopen(u,timeout=timeout).read();break
        except urllib.error.HTTPError as e:
            if e.code in(403,429):
                STOP[0]=True; raise RuntimeError(f'refused {e.code} {u}')
            if e.code==404: raise
            time.sleep(3*(k+1))
        except Exception as e:
            if 'Tunnel connection failed' in str(e): # redirected to the bot-check page: a refusal, stop
                STOP[0]=True; raise RuntimeError('refused (bot check) '+u)
            time.sleep(3*(k+1))
    else: raise RuntimeError('failed '+u)
    open(f,'wb').write(b)
    return b if binary else dec(b)
def dec(b):
    try:return b.decode('utf8')
    except UnicodeDecodeError:return b.decode('cp1252','replace')
N={'a':'http://www.w3.org/2005/Atom','d':'http://purl.org/dc/terms','g':'http://schemas.google.com/books/2008','o':'http://a9.com/-/spec/opensearchrss/1.0/'}
clean=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',html.unescape(html.unescape(s or '')))).strip()
def feed(q,full=False,start=1,n=20,lang='es'):
    p={'q':q,'max-results':n,'start-index':start}
    if lang:p['lr']=lang
    if full:p['min-viewability']='full'
    r=ET.fromstring(get('https://books.google.com/books/feeds/volumes?'+urllib.parse.urlencode(p)))
    out=[]
    for e in r.findall('a:entry',N):
        g=lambda t:' / '.join(x.text or '' for x in e.findall(t,N))
        v=e.find('g:viewability',N)
        out.append(dict(id=g('d:identifier').split(' / ')[0],title=g('d:title'),creator=g('d:creator'),date=g('d:date'),lang=g('d:language'),pub=g('d:publisher'),view=v.get('value').split('#view_')[-1] if v is not None else '',desc=clean(g('d:description'))))
    return int(r.findtext('o:totalResults','0',namespaces=N)),out
def sweep(q,full=False,maxn=100,lang='es'):
    res=[];s=1;tot=0
    while s<=maxn:
        t,o=feed(q,full,s,20,lang);tot=t or tot;res+=o
        if len(o)<20:break
        s+=20
    return tot,res
def inside(vid,q):
    u=f'https://books.google.com/books?id={vid}&q={urllib.parse.quote_plus(q)}&jscmd=SearchWithinVolume'
    d=json.loads(get(u))
    return d.get('number_of_results',0),[(r.get('page_id'),r.get('page_number'),clean(r.get('snippet_text'))) for r in d.get('search_results',[])]
def pageimg(vid,pid,w=1280):
    f=f'{C}/{vid}_{pid}.png'
    if os.path.exists(f):return f
    d=json.loads(get(f'https://books.google.com/books?id={vid}&pg={pid}&jscmd=click3'))
    for x in d['page']:
        if x['pid']==pid and x.get('src'):
            b=get(x['src']+f'&w={w}',binary=True);open(f,'wb').write(b);return f
    return None
def ocr(vid,pid):
    t=f'{C}/{vid}_{pid}.txt'
    if os.path.exists(t):return open(t).read()
    im=pageimg(vid,pid)
    if not im:return ''
    s=subprocess.run(['tesseract',im,'-','-l','spa','--psm','3'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout
    open(t,'w').write(s);return s
def ia(id_):
    t=get(f'https://archive.org/stream/{id_}/{id_}_djvu.txt',timeout=120,pace=False)
    m=re.search(r'<pre>(.*?)</pre>',t,re.S);return html.unescape(m.group(1)) if m else ''
