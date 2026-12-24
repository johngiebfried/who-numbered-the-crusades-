"""Build strand L tables from the review files. Needs the working folder (harvest, pool, reviews)."""
import csv,re,json,pickle,collections,os,sys
import hv,rs
from rv import G,best
from rs import top
from ev import key
from harvrx import st
P=json.load(open('/home/user/w/pool.json'));H=hv.load();OUT='/home/user/who-numbered-the-crusades-/data/strand_l/';os.makedirs(OUT,exist_ok=True)
NAME={'H6':'Henry VI 1197','C':'Constantinople 1202-04','D':'Damietta 1217-21','F':'Frederick II 1228-29','B':'Barons 1239-41','L1':'Louis IX 1248-54','L2':'Tunis 1270','E':'Lord Edward 1271-72','CH':"Children's 1212",'E3':'Third 1189-92','E1':'First','E2':'Second','X':'rhetorical or other','?':''}
OV={}
for f in('ov1.txt','ov2.txt','ov3.txt'):
    for l in open(f):
        w=l.split()
        if not w:continue
        d=dict(ord={},T=False,nav=False,tr='',dup='',drop=False,f=f)
        for x in w[1:]:
            if x=='DROP':d['drop']=True
            elif x=='T':d['T']=True
            elif x=='NAV':d['nav']=True
            elif x.startswith('tr:'):d['tr']=x[3:]
            elif x.startswith('dup:'):d['dup']=x[4:]
            else:
                m=re.match(r'(\d+)=(\S+)',x)
                if m:d['ord'][int(m[1])]=m[2].split('/')[0]
        OV[w[0]]=d
TINC={l.strip() for l in open('tinc.txt') if l.strip()}
NUMW=dict(siete=7,ocho=8,nueve=9,seis=6,cinco=5,diez=10);NUMW.update({str(k):k for k in(6,7,8,9)})
TR=re.compile(r'\b(siete|ocho|nueve|seis|cinco|diez|7|8|9|6)\b( \w+)? ?[Cc][Rr][Uu]\W{0,3}[Zz][Aa][Dd][Aa][Ss]',re.I)
def tot(r):
    for m,pg,x,l in r['tot']:
        x=re.sub(r'\s+',' ',x);a=TR.search(x)
        if a and not re.search('husit|predicaci|bula',x[max(0,a.start()-60):a.end()+60],re.I):return NUMW[a[1].lower()],pg,x[max(0,a.start()-28):a.end()+60],l
    return None
def cut(s,y):
    s=re.sub(r'\s+',' ',s or '').strip();w=s.split()
    return ' '.join(w[:8] if (y or 9999)>1930 else w[:26])
def scheme(o):
    M=dict(modern_eight={4:'C',5:'D',6:'F',7:'L1',8:'L2'},moreri_eight={4:'H6',5:'C',6:'D',7:'L1',8:'L2'},syllabus_seven={4:'C',5:'F',6:'L1',7:'L2'},barons_sixth_eight={4:'C',5:'D',6:'B',7:'L1',8:'L2'},six={4:'C',5:'L1',6:'L2'})
    o={k:v for k,v in o.items() if v not in('?','X') and k>=4}
    if len(o)<2:return 'too_few'
    fit=[(k,sum(M[k].get(a)==b for a,b in o.items())) for k in M if all(M[k].get(a)==b for a,b in o.items())]
    return '/'.join(k for k,_ in fit) if fit else 'other'
def meta(i):
    if i in H:
        u=hv.U[i];c=u.get('creator') or '';c='; '.join(c) if isinstance(c,list) else c;t=u.get('title') or '';t=t[0] if isinstance(t,list) else t
        return dict(year=hv.yr(i),title=t,creator=c,source='archive.org',url='https://archive.org/details/'+i,lang='es')
    p=P[i];return dict(year=p['y'],title=p['title'],creator=p['creator'],source='google_books',url='https://books.google.com/books?id='+i,lang=p['lang'])
EV={'full':'full_text_searched','inv':'in_volume_search','desc':'snippet'}
works={};claims=[]
def work(i):
    if i not in works:
        m=meta(i);works[i]=dict(source_id=i,**m,translated_from='',copies=1,earliest_copy_year=m['year'],duplicate_of='',navarre_bridge='',evidence='',scheme='',highest_ordinal='',stated_total='',iberian_codes='',review='')
    return works[i]
def add(r,k,L):
    i=r['id'];ov=OV.get(i);y=r['y'] or 0;o=best(r);g={}
    for n in o:
        if n in('ult',10) :continue
        g[n]=top(*o[n])
    if ov:
        if ov['drop']:return
        g=dict(ov['ord'])
    else:
        g={n:x for n,x in g.items() if x!='?'}
        if r['src']=='ia':g={n:x for n,x in g.items() if x not in('E1','E2','E3')}
    tt=tot(r) if (i in TINC or (ov and ov['T'])) else None
    if not g and not tt:return
    w=work(i);w['copies']=k;w['earliest_copy_year']=min([x['y'] for x in L if x['y']] or [y])
    lv=set()
    for n,x in sorted(g.items()):
        b=o[n][1] if n in o else None;lv.add(b[3] if b else 'desc')
        claims.append(dict(source_id=i,claim_type='ordinal',ordinal=n,referent=x if x!='?' else '',referent_label=NAME.get(x,x),phrase=cut(b[2],y) if b else '',locator=(b[1] if b else ''),evidence=EV[b[3]] if b else 'snippet',coder='claude_read' if ov else 'claude_read',notes='' if x!='?' else 'ordinal seen, referent not recorded'))
    if tt:
        lv.add(tt[3]);claims.append(dict(source_id=i,claim_type='total',ordinal=tt[0],referent='',referent_label='',phrase=cut(tt[2],y),locator=tt[1],evidence=EV[tt[3]],coder='claude_read',notes=''));w['stated_total']=tt[0]
    w['evidence']='full_text_searched' if r['src']=='ia' else 'in_volume_search' if 'inv' in lv else 'snippet'
    w['highest_ordinal']=max(g) if g else '';w['scheme']=scheme(g) if g else 'total_only';w['review']='hand' if ov else 'machine_proposed_all_rows_read'
    if ov:w['translated_from']=ov['tr'];w['navarre_bridge']='yes' if ov['nav'] else '';w['duplicate_of']=ov['dup']
done=set()
for src in('gb','ia'):
    for r,k in rs.items(src):
        L=G[key(r['t'],r['c'],r['y'])];add(r,k,[x for x in L if x['src']==src])
# ids in the override files that the grouping hides behind another copy
R={r['id']:r for L in G.values() for r in L}
hidden=[i for i,o in OV.items() if i not in works and not o['drop'] and i in R]
for i in hidden:add(R[i],1,[R[i]])
missing=[i for i,o in OV.items() if i not in works and not o['drop']]
for l in open('manual.txt'):
    i,n,ph,loc,tr=l.rstrip('\n').split('|');w=work(i);w.update(evidence='in_volume_search',scheme='total_only',stated_total=int(n),translated_from=tr,review='hand')
    claims.append(dict(source_id=i,claim_type='total',ordinal=int(n),referent='',referent_label='',phrase=ph,locator=loc,evidence='in_volume_search',coder='claude_read',notes=''))
ib=[]
def ibadd(i,code,camp,phr,loc,ev,coder,notes=''):
    try:w=work(i)
    except KeyError:return
    if not w['evidence']:w['evidence']=ev;w['review']='iberian_only'
    ib.append(dict(source_id=i,code=code,campaign=camp,phrase=cut(phr,w['year']),locator=loc,evidence=ev,coder=coder,notes=notes))
P.setdefault('D0w3HAuOboAC',dict(title='Las glorias nacionales',creator='(ed. 1853)',y=1853,lang='es'))
for l in open('ibhand.txt'):
    i,c,camp,ph,loc,no=l.rstrip('\n').split('|');ev='full_text_searched' if i in H else 'snippet' if loc in('desc','title') else 'in_volume_search'
    ibadd(i,c,camp,ph,loc,ev,'claude_read',no)
if os.path.exists('ibearly.txt'):
    for l in open('ibearly.txt'):
        i,c,camp,ph,loc,no=l.rstrip('\n').split('|');ibadd(i,c,camp,ph,loc,'full_text_searched','claude_read',no)
import icon
EX=open('ibx.txt').read().split();REP=dict(l.split() for l in open('ibrep.txt'));seen=set()
for o in sorted(icon.out.values()):
    y,i,t,c,src,sn=o[:6]
    if any(i.startswith(e) for e in EX) or re.search(r'bello sexo|derecha cat|Teut[oó]nic',sn):continue
    q=re.sub(r'\W','',sn[60:110]);dupl=q in seen;seen.add(q)
    j=max(0,st(sn).find(o[6]));a=max(0,j-(0 if (y or 0)>1930 else 45))
    a=sn.rfind(' ',0,a+1)+1 if a else 0
    ibadd(i,REP.get(i,'I_continuous'),'the whole Reconquista',sn[a:a+170],'window' if src=='ia' else 'desc','full_text_searched' if src=='ia' else 'snippet','claude_read','same wording as another copy' if dupl else '')
import ibr
hand={(x['source_id'],x['code']) for x in ib}
for y,i,t,c,b in ibr.rows(1500,1960):
    if (i,'I_named') not in hand:ibadd(i,'I_named',b[1],b[3][40:],round(b[2],4),'full_text_searched','machine_located','nearest campaign word; passage not hand-coded')
for i,w in works.items():w['iberian_codes']=';'.join(sorted({x['code'] for x in ib if x['source_id']==i}))
SER=dict(l.split() for l in open('series.txt'))
for l in open('dupx.txt'):
    a,b=l.split();works[a]['duplicate_of']=b
TD=dict(l.split() for l in open('textdate.txt'))
for i,w in works.items():w['text_first_printed']=TD.get(i,'');w['series']=SER.get(i) or re.sub(r'[^a-z0-9]+','-',key(str(w['title']),str(w['creator']),w['year'])).strip('-')
ids={i:f'sl-{n:04d}' for n,i in enumerate(sorted(works,key=lambda i:(works[i]['year'] or 9999,i)),1)}
for w in works.values():
    if w['duplicate_of']:w['duplicate_of']=ids.get(w['duplicate_of'],w['duplicate_of'])
def dump(f,rows,cols):
    with open(OUT+f,'w',newline='') as h:
        c=csv.DictWriter(h,cols,extrasaction='ignore');c.writeheader();c.writerows(rows)
wc=['work_id','source','source_id','year','text_first_printed','title','creator','lang','translated_from','series','copies','earliest_copy_year','duplicate_of','evidence','review','scheme','highest_ordinal','stated_total','navarre_bridge','iberian_codes','url']
dump('works_es.csv',[dict(w,work_id=ids[i],year=w['year'] or '') for i,w in sorted(works.items(),key=lambda x:ids[x[0]])],wc)
claims.sort(key=lambda c:(ids[c['source_id']],c['claim_type'],c['ordinal']))
dump('claims_es.csv',[dict(c,claim_id=f'lc{n:05d}',work_id=ids[c['source_id']]) for n,c in enumerate(claims,1)],['claim_id','work_id','claim_type','ordinal','referent','referent_label','phrase','locator','evidence','coder','notes'])
ib.sort(key=lambda c:(ids[c['source_id']],c['code']))
dump('iberia.csv',[dict(c,row_id=f'li{n:04d}',work_id=ids[c['source_id']]) for n,c in enumerate(ib,1)],['row_id','work_id','code','campaign','phrase','locator','evidence','coder','notes'])
num={i for i,w in works.items() if w['highest_ordinal'] and w['source']=='archive.org'}
def copyset():
    s=set()
    for L in G.values():
        x=[r['id'] for r in L if r['src']=='ia']
        if any(i in num for i in x):s|=set(x)
    return s
cs=copyset()
dump('frame.csv',[dict(source_id=i,year=hv.yr(i) or '',title=re.sub(r'\s+',' ',str(meta(i)['title']))[:120],creator=meta(i)['creator'][:60],chars=r['len'],cruzada_mentions=r['cr'],readable='yes' if r['len']>20000 else 'no',ordinal_4plus='yes' if i in cs else 'no') for i,r in sorted(H.items(),key=lambda x:(hv.yr(x[0]),x[0]))],['source_id','year','title','creator','chars','cruzada_mentions','readable','ordinal_4plus'])
print(len(works),len(claims),len(ib),'missing',missing[:20],len(missing))
print(collections.Counter(w['scheme'] for w in works.values() if w['scheme']));print(collections.Counter(x['code']+'/'+x['coder'][:6] for x in ib))
