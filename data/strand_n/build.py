"""Strand N: clean the name hits, attach them to texts and claims, run tests N1-N3. Usage: build.py HITS.csv IDS.json UNITS.csv"""
import pandas as pd,json,sys,re,collections
from scipy.stats import fisher_exact
hp,ip,up=sys.argv[1:4]; D='data/strand_n/'
h=pd.read_csv(hp,dtype=str).fillna(''); ids=json.load(open(ip)); u=pd.read_csv(up,dtype=str).fillna('').set_index('work_id')
w=pd.read_csv('data/works.csv',dtype=str).fillna('').set_index('work_id')
cnt=h[h.case_id=='_N']; h=h[h.case_id!='_N'].copy()
def rej(r):
    for x in R.itertuples():
        if r.ia_id.startswith(x.ia_prefix) and r.case_id==x.case_id and (not x._3 or r['class']==x._3) and (not x.contains or x.contains in r.context): return x.reason
    if r.case_id=='PEO' and r['class']=='leader' and "'s <>" not in r.match and "hermit's" not in r.match: return 'the preaching of the First'
    if r.case_id=='PEO' and r.ordinal_before: return 'First Crusade of the people'
    if r.ordinal_before and r['class'] in('target','leader','date'): return 'APPOSED'   # "the fourth crusade, under Baldwin": the number is the name
    return ''
R=pd.read_csv(D+'rejects.csv',dtype=str).fillna('')
h['reject']=h.apply(rej,axis=1)
h['work_ids']=h.ia_id.map(lambda i:';'.join(ids[i]))
h['text_id']=h.ia_id.map(lambda i:u.text_id.get(ids[i][0],ids[i][0])); h['series_id']=h.ia_id.map(lambda i:u.series_id.get(ids[i][0],ids[i][0]))
h['year']=h.ia_id.map(lambda i:min(int(w.year_sort[k] or 9999) for k in ids[i])); h['language']=h.ia_id.map(lambda i:w.language[ids[i][0]])
h.drop(columns=['context']).assign(context=h.context.str[60:210]).to_csv(D+'name_hits.csv',index=False)
g=h[h.reject=='']
KEY=[('C',r'gre[ec]|grie|byz|biz|const|konst|costant','Constantinople/Greeks'),('C',r'lat','Latin'),('C',r'ven','Venetian'),('C','.','leader'),
('D',r'dami','Damietta'),('D',r'andr|hung|hongr|ungar','Andrew/Hungary'),('D','.','John of Brienne'),
('H6',r'germ|deut|all[ e]m|ted','German'),('H6',r'.','Henry VI'),('B',r'baron','barons'),('B','rich|corn','Richard'),('B','.','Theobald'),
('L1','.','Egypt'),('L2','.','Tunis'),('PEO',r'herm|erm','Peter'),('PEO','.','people/poor')]
def key(r):
    if r['class']=='date': return 'date'
    for c,rx,k in KEY:
        if c==r.case_id and re.search(rx,r.match): return k
    return r.case_id
g=g.assign(key=g.apply(key,axis=1))
# ---- N2 agreement
c=pd.read_csv('data/claims.csv',dtype=str).fillna(''); rl=pd.read_csv('data/referent_links.csv',dtype=str); rl=rl[rl.relation=='comprises']
b=c.merge(rl[['referent_id','other_id']],on='referent_id',how='left'); b['case_id']=b.other_id.fillna(b.referent_id).replace({'R0002':'C1101','R0003':'BOH','R0006':'ALB'})
b=b.merge(u[['text_id','series_id']],left_on='work_id',right_index=True)
o=b[(b['count']=='main')&(b.claim_type=='ordinal')]
num=set(zip(o.text_id,o.case_id)); un=b[(b['count']=='main')&b.claim_type.isin(['unnumbered','included','absent'])]; unn=set(zip(un.text_id,un.case_id))-num
cases=pd.read_csv(D+'cases.csv').set_index('case_id'); reg=['H6','C','D','F','B','L1','L2','E']
texts={u.text_id.get(ids[i][0],ids[i][0]) for i in cnt.ia_id}
out=[]
for k in cases.index:
    x=g[(g.case_id==k)]; n=x[x['class']!='date']; m=n.drop_duplicates(['text_id','key']).key.value_counts()
    nt=n.text_id.nunique(); nn=n.loc[[i for i,t in zip(n.index,n.text_id) if (t,k) not in num]]; m2=nn.drop_duplicates(['text_id','key']).key.value_counts()
    out.append([k,cases.label[k],o[o.case_id==k].text_id.nunique(),nt,x[x['class']=='date'].text_id.nunique(),x[x['class']=='fixed'].text_id.nunique(),
      m.index[0] if len(m) else '',round(m.iloc[0]/nt,2) if nt else None,len(m),nn.text_id.nunique(),round(m2.iloc[0]/nn.text_id.nunique(),2) if len(m2) else None,x[x['class']!='date'].year.min() if nt else None])
t=pd.DataFrame(out,columns='case label texts_numbering texts_naming texts_date fixed top agree n_names naming_unnumbered agree_unnumbered first_named'.split()); print(t.to_string()); t.to_csv(D+'n2_agreement.csv',index=False)
print('texts scanned',len(texts))
lx=g[g.case_id=='LX']; print('Louis (either)',lx.text_id.nunique(),lx.series_id.nunique())
# ---- N3 within texts
print('\nN3: number status by whether a fixed/target name is found (texts scanned, status recorded)')
S=[0,0,0]
for unit in ('text_id','series_id'):
  mh=[0,0]
  for k in ['H6','C','D','L1','L2','B','F','E','ALB','CH']:
    nm=set(g[(g.case_id==k)&g['class'].isin(['fixed','target','people'])][unit])
    if unit=='text_id': N={a for a,q in num if q==k}&texts; U={a for a,q in unn if q==k}&texts
    else:
        mp=dict(zip(u.text_id,u.series_id)); N={mp.get(a,a) for a,q in num if q==k and a in texts}; U={mp.get(a,a) for a,q in unn if q==k and a in texts}-N
    a,bb,cc,d=len(N&nm),len(U&nm),len(N-nm),len(U-nm); T=a+bb+cc+d
    if T: mh[0]+=a*d/T; mh[1]+=bb*cc/T
    print(unit[:4],k,f'named: {a}/{a+bb} numbered; not named: {cc}/{cc+d}', 'Fisher p=%.2f'%fisher_exact([[a,bb],[cc,d]])[1])
  print('  Mantel-Haenszel odds ratio',round(mh[0]/mh[1],2) if mh[1] else None)
