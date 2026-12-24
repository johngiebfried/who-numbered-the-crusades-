import sys,lib;from lib import *
lib.GAP=3
for l in sys.stdin:
    if not l.strip():continue
    v,*qs=l.strip().split('|');print('=====',v)
    for q in qs:
        try:n,h=inside(v,q)
        except Exception as e:print('ERR',str(e)[:60]);continue
        print('--',q,n)
        for a,b,s in h[:12]:print('  ',a,b,s[:330])
