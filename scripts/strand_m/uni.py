import json,collections;from lib import *;from concurrent.futures import ThreadPoolExecutor as T
V='(venezia OR veneta OR veneto OR veneti OR veneziana OR veneziano OR veneziani OR veneziane OR venetia OR venetiana OR venetiane OR venetiani OR venetorum OR venetum OR venetae OR venetarum OR venice OR viniziana OR viniziane OR viniziani OR vinitiana OR vinegia OR "repubblica veneta" OR dogi OR "san marco")'
C={'ven_hist':f'title:({V} AND (storia OR istoria OR historia OR historie OR istorie OR storie OR historiarum OR historiae OR cronaca OR cronica OR chronica OR chronicon OR cronache OR annali OR annales OR rerum OR dogi OR doge OR duci OR ducum OR vite OR compendio OR sommario OR fasti OR cronologia OR origine OR origini OR memorie OR notizie OR fatti OR imprese OR guerre))',
'ven_other':f'title:({V} AND (commercio OR marina OR colonie OR dominio OR governo OR costituzione OR oriente OR levante OR costantinopoli OR constantinopoli OR crociata OR crociate OR arsenale OR patrizie OR famiglie OR letteratura OR viaggiatori OR navigazione OR politica OR guida OR descrizione OR inscrizioni OR iscrizioni OR monumenti OR documenti OR cavalli OR diritto OR costumi OR chiese OR lezioni OR discorsi OR ateneo OR archivio))',
'ven_people':'title:(dandolo OR sabellico OR sabellici OR ramusio OR ramusius OR rhamnusius OR sanudo OR sanuto OR "bernardo giustiniani" OR morosini OR "paolo paruta" OR sansovino OR caroldo OR navagero OR "martin da canal" OR "martino da canale" OR giustiniano OR verdizzotti OR vianoli OR sandi OR laugier OR filiasi OR marin OR tentori OR romanin OR cappelletti OR molmenti OR cicogna OR foscarini OR daru OR zanotto OR mutinelli OR galibert) AND title:(vene* OR vini* OR doge OR dogi OR storia OR historia OR istoria OR cronaca OR chronicon OR constantinopol* OR costantinopoli OR duci)',
'cp1204':'title:((costantinopoli OR constantinopoli OR constantinopolitano OR constantinopolitana OR bisanzio OR byzantina OR "impero latino" OR villehardouin OR villarduino OR "romania") AND (storia OR istoria OR historia OR conquista OR bello OR crociata OR crociate OR veneziani OR guerra OR impero OR imperio))',
'it_crus':'title:(crociata OR crociate OR crociati OR "terra santa" OR gerusalemme OR michaud OR templari)',
'it_univ':'title:("storia universale" OR "historia universale" OR "istoria universale" OR "medio evo" OR medioevo OR "storia generale" OR "storia d\'italia" OR "storia d\'italia" OR "historia d\'italia" OR "annali d\'italia" OR "storia italiana" OR "storia degli italiani" OR "compendio di storia" OR "mappamondo istorico" OR "historie del mondo" OR "supplemento delle croniche" OR "storia ecclesiastica" OR "storia della chiesa")',
'it_ref':'title:(enciclopedia OR "dizionario storico" OR "dizionario universale" OR "dizionario di erudizione" OR "dizionario enciclopedico" OR "dizionario geografico" OR "dizionario biografico")',
'it_city':'title:((genova OR genovese OR genovesi OR pisa OR pisana OR firenze OR fiorentine OR monferrato OR milano OR padova OR verona OR vicenza OR treviso OR dalmazia OR zara) AND (storia OR istoria OR historia OR historie OR istorie OR cronaca OR annali))'}
LANG='(ita OR Italian OR lat OR Latin OR vec OR italiano)'
U={}
def f(a):
    k,p=a;q=f'{C[k]} AND language:{LANG} AND mediatype:texts AND -collection:(inlibrary OR printdisabled)'
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q,'rows':1000,'page':p,'output':'json'})+''.join('&fl[]='+x for x in('identifier','title','creator','date','volume','language','publisher','imagecount'))
    d=json.loads(get(u,pace=False))['response'];return k,p,d['numFound'],d['docs']
with T(4) as ex:
    for k,p,n,D in ex.map(f,[(k,p) for k in C for p in(1,2,3)]):
        if p==1:print(k,n)
        for d in D:U.setdefault(d['identifier'],{**d,'cat':[]})['cat'].append(k)
print(len(U));json.dump(U,open('ia_uni.json','w'))
print(sorted(collections.Counter(int((re.search(r'\d{4}',str(d.get('date','')))or['0'])[0])//25*25 for d in U.values()).items()))
