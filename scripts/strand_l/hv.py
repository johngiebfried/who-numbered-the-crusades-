import json,sys,re
U={}
import glob
for f in ['/home/user/w/ia_uni.json','/home/user/w/ia_uni2.json']:
    try:U.update(json.load(open(f)))
    except FileNotFoundError:pass
def load():
    R={}
    for f in glob.glob('/home/user/w/harv*.jsonl'):
        for l in open(f):r=json.loads(l);R[r['id']]=r
    return R
ESV=dict(zip(range(30,52),(1775,1776,1779,1781,1784,1786,1787,1789,1793,1795,1796,1798,1801,1819,1826,1832,1836,1850,1862,1865,1866,1879)))
def yr(i):
    e=re.match(r'esp[aan]*asagrada\w*?th?e?a?(\d\d)',i)
    if e and int(e[1]) in ESV:return ESV[int(e[1])]
    m=re.match(r'\d{4}',str(U.get(i,{}).get('date','')));return int(m.group()) if m else 0
def ti(i,n=55):
    u=U.get(i,{});c=u.get('creator','');c=c[0] if isinstance(c,list) else c;t=u.get('title','');t=t[0] if isinstance(t,list) else t
    return f"{yr(i)} {i} {re.sub(r'[^\w ]+',' ',str(t))[:n]} v{str(u.get('volume',''))[:5]} | {str(c)[:18]}"
HI=re.compile(r'cuart|quart|quint|sext|sest|sep|set|oct|nov|non|dec|ult|^[4-9]|^(iv|v|vi|vii|viii|ix)\b|(tres|cuatro|quatro|cinco|seis|siete|ocho|nueve|diez|once|doce) |ada\W+(iv|v|vi|vii|viii|ix|cuart|quart|quint|sext|sep|oct|ult)')
def hi(r):return [n for n in r['nums'] if HI.search(n)]
