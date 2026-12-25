"""Strand N, N1 and N6: how well does each fact sort the regularly numbered crusades from the rest?"""
import pandas as pd
from scipy.stats import fisher_exact
c=pd.read_csv('data/strand_n/cases.csv').set_index('case_id'); reg=['H6','C','D','F','B','L1','L2','E']; c['num']=c.index.isin(reg)
c['not_nameable']=1-c.nameable
c['east_and_papal']=c.dest_east*c.papal_call
S={'all 26':c,'East only (19)':c[c.theatre=='east'],'East after 1147 (13)':c[(c.theatre=='east')&(c.start>1147)],'East, papal call (14)':c[(c.theatre=='east')&(c.papal_call==1)]}
rows=[]
for n,x in S.items():
    for f in ['not_nameable','dest_east','crowned_on_campaign','barker_disaster_or_crown','discrete_event','papal_call','east_and_papal']:
        a=((x[f]==1)&x.num).sum(); b=((x[f]==1)&~x.num).sum(); d=((x[f]==0)&x.num).sum(); e=((x[f]==0)&~x.num).sum()
        rows.append([n,f,f'{a}/{a+b}',f'{d}/{d+e}',f'{a+e}/{len(x)}',round(fisher_exact([[a,b],[d,e]])[1],3)])
t=pd.DataFrame(rows,columns=['cases','fact','numbered_if_yes','numbered_if_no','sorted_right','fisher_p']); print(t.to_string()); t.to_csv('data/strand_n/n6_rivals.csv',index=False)
