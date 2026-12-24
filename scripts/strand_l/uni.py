import json;from lib import *;from concurrent.futures import ThreadPoolExecutor as T
C={'universal':'title:("historia universal" OR "historia general" OR "edad media" OR "historia media" OR "historia del mundo" OR "historia de los siglos" OR "historia imperial" OR "civilizacion")',
'church':'title:("historia eclesiastica" OR "historia de la iglesia" OR "historia pontifical" OR "historia del cristianismo" OR "historia de los papas" OR "siglos del christianismo" OR "año cristiano" OR "año christiano")',
'spain':'title:("historia de españa" OR "historia de espana" OR "cronica general" OR "coronica general" OR "chronica general" OR "compendio historial" OR "historia critica de españa" OR "españa sagrada" OR "reyes catolicos" OR "historia general de españa")',
'region':'title:((historia OR anales OR cronica OR coronica OR memorias OR historias) AND (cataluña OR aragon OR navarra OR valencia OR castilla OR andalucia OR granada OR toledo OR sevilla OR cordoba OR mallorca OR leon OR burgos OR segovia OR jaen OR murcia OR barcelona OR galicia OR alfonso OR fernando OR jaime))',
'crusade':'title:(cruzada OR cruzadas OR templarios OR "tierra santa" OR "san juan" OR "ordenes militares" OR "malta" OR ultramar OR jerusalen OR moros OR arabes OR reconquista)',
'reference':'title:("diccionario historico" OR "diccionario universal" OR "enciclopedia" OR "diccionario enciclopedico" OR "gran diccionario" OR "encyclopedia metodica" OR "diccionario biografico" OR "diccionario geografico" OR "diccionario de teologia" OR "diccionario popular")',
'school':'title:((programa OR lecciones OR curso OR manual OR elementos OR compendio OR nociones OR resumen OR epitome OR tratado OR cuadro) AND (historia OR cronologia))',
'milit':'title:((historia OR arte OR historico) AND (militar OR marina OR comercio OR caballeria OR literatura))'}
U={}
def f(a):
    k,p=a;q=f'{C[k]} AND language:(spa OR Spanish OR español) AND mediatype:texts AND date:[1500-01-01 TO 1935-12-31] AND -collection:(inlibrary OR printdisabled)'
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q,'rows':500,'page':p,'output':'json'})+''.join('&fl[]='+x for x in('identifier','title','creator','date','volume'))
    d=json.loads(get(u,pace=False))['response'];return k,p,d['numFound'],d['docs']
with T(4) as ex:
    for k,p,n,D in ex.map(f,[(k,p) for k in C for p in(1,2)]):
        if p==1:print(k,n)
        for d in D:U.setdefault(d['identifier'],{**d,'cat':[]})['cat'].append(k)
print(len(U));json.dump(U,open('/home/user/w/ia_uni.json','w'))
import collections
print(sorted(collections.Counter(int(str(d.get('date','0'))[:4])//25*25 for d in U.values()).items()))
