import lib,json,sys;from lib import *
lib.GAP=0.9
P={};log=[]
for l in open(sys.argv[1]):
    if not l.strip():continue
    q,lang,mx=(l.strip().split('|')+['it','40'])[:3]
    try:t,o=sweep(q,False,int(mx),lang)
    except Exception as e:print('ERR',q,str(e)[:80]);continue
    for x in o:
        p=P.setdefault(x['id'],{**x,'descs':[],'q':[]});p['q'].append(q)
        if x['desc'] not in p['descs']:p['descs'].append(x['desc'])
    log.append(f'2026-12-25|{q}|{lang}|{t}|{len(o)}|')
json.dump([P,log],open(sys.argv[1]+'.json','w'),ensure_ascii=False);print(len(P))
