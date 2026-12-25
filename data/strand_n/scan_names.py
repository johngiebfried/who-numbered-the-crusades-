"""Strand N: find non-ordinal names of crusades in full texts. See notes/strand-n-protocol.md.
Usage: scan_names.py TEXT_DIR WORKS_JSON OUT.csv   (WORKS_JSON: archive.org id -> [work_id])
Each crusade word becomes <>; patterns are tried on ~8 words either side."""
import re,sys,json,csv,os
from multiprocessing import Pool
A="['’`´]"
W={'English':r"\b(?:crusades?|cru[sf]ades?|croi[sf]ades?|croi[sf]ados?|holy wars?)\b",
'French':r"\b(?:croi[sfz]ades?)\b",
'German':r"\b(?:[kc]reu[tz]+[- ]?zug(?:e?s|e)?|[kc]reu[tz]+[- ]?z[üu]ge[n]?|[kc]reu[tz]+[- ]?fahrt(?:en)?)\b",
'Italian':r"\b(?:crociat[ae])\b",'Spanish':r"\b(?:cruzadas?)\b"}
W['Dutch']=r"\b(?:kruis(?:toc?ht|vaa?rt|togt)(?:en)?)\b"
P={}
def add(l,case,cls,rx): P.setdefault(l,[]).append((case,cls,re.compile(rx)))
E='English'
ag=r"<> (?:\w+ ){0,1}?(?:against|on|to|in|of|upon) (?:the )?(?:\w+ ){0,1}?"
ofl=r"<> (?:of|under|led by|by) (?:the )?(?:emperor |king |prince |lord |earl |count |saint |st\.? |young )*"
for c,k,r in [
('PEO','fixed',rf"(?:people{A}s|peoples{A}?|peasant{A}?s{A}?|paupers{A}?) <>|<> of the (?:people|poor|paupers|peasants)"),('PEO','leader',r"hermit'?s <>|"+ofl+r"peter the hermit"),
('C1101','date',r"<> of (?:a\.? ?d\.? ?)?110[01]"),('C1101','fixed',rf"faint[- ]hearted <>|<> of the faint|lombard <>"),
('NOR','fixed',r"norwegian <>"),('NOR','leader',rf"sigurd{A}?s <>|"+ofl+"sigurd"),
('BOH','leader',rf"bo[eh]+[a-z]*mond{A}?s <>|"+ofl+r"bo[eh]+[a-z]*mond"),
('WEN','fixed',r"(?:wendish|slavic) <>"),('WEN','target',ag+r"(?:wends|slavs|sclav\w+|obotrites)\b"),
('LIV','fixed',r"(?:livonian|baltic|northern) <>"),('LIV','target',ag+r"livonia\w*"),
('PRU','fixed',r"prussian <>"),('PRU','target',ag+r"prussia\w*"),
('NAV','target',ag+r"(?:las )?navas"),
('STE','fixed',r"stedinger <>"),('STE','target',ag+r"stedinge\w*"),
('ARA','fixed',r"aragonese <>"),('ARA','target',r"<> against (?:peter |king peter |pedro )?(?:of )?arr?agon"),
('H6','fixed',r"\bgerman <>\b(?!s)|emperor's <>"),('H6','people',r"<> of the germans"),('H6','leader',r"henry (?:vi|the sixth|6)\W*s? <>|"+ofl+r"henry (?:vi|the sixth)\b"),('H6','date',r"<> of (?:119[5678])"),
('C','target',r"<> (?:\w+ )?(?:against|on|to|of|upon) (?:the )?(?:greek empire|byzanti\w+|greeks|const[ao]ntinople)"),('C','fixed',r"constantinopolitan <>"),('C','leader',ofl+r"(?:baldwin|dandolo|villehardouin|boniface)|(?:villehardouin|dandolo)\W*s <>"),('C','date',r"<> of 120[234]"),
('ALB','fixed',r"albigen\w+ <>"),('ALB','target',ag+r"(?:(?:heretics?|heretical) )?albi\w*|"+ag+r"languedoc"),('ALB','leader',ofl+r"(?:simon )?de montfort"),
('CH','fixed',rf"child(?:ren)?{A}?s?{A}? <>|<> of (?:the )?children|boys{A} <>"),
('D','target',r"(?:damietta|damiata) <>|"+ag+r"dami[ea]t\w+"),('D','fixed',r"hungarian <>"),('D','leader',ofl+r"(?:andrew|john (?:of|de) brienne|pelagius)"),('D','date',r"<> of 121[789]"),
('F','leader',rf"frederick(?: ii| the second)?{A}?s? <>|"+ofl+r"frederick? (?:ii|the second|of hohenst)"),('F','date',r"<> of 122[789]"),('F','fixed',r"imperial <>"),
('B','fixed',rf"barons?{A}? <>|<> of the barons"),('B','leader',ofl+r"(?:theobald|thibau[td]|richard of cornwall|richard,? earl|richard earl)|(?:theobald|thibau[td]|cornwall)\W*s <>"),('B','date',r"<> of (?:12(?:39|40|41))"),
('SHE','fixed',rf"shepherds?{A}?s? <>|<> of (?:the )?(?:shepherds|pastou?reaux)|pastou?reaux <>"),
('LX','leader',rf"(?:louis(?: ix| the ninth)?|st\W* louis){A}s <>|"+ofl+r"louis(?!,? (?:vii|the seventh|le jeune|the young))"),
('L1','target',r"egyptian <>\b(?!s)|<> (?:against|to|in|of) egypt"),('L1','date',r"<> of 12(?:48|49|50)"),
('L2','target',r"(?:tunisian|tunis) <>|"+ag+r"tunis\w*"),('L2','date',r"<> of 1270"),
('E','leader',rf"edward\W*s? <>|"+ofl+r"edward"),('E','date',r"<> of 127[12]"),('E','fixed',r"english <>\b(?!s)"),
]: add(E,c,k,r)
E='French'
de=r"<> (?:\w+ )?(?:de |du |des |d ?' ?|en |[àa] |contre |sur )(?:l ?' ?|la |le |les )?"
ld=r"<> (?:de |du |d ?' ?|par |sous |conduite par )(?:l'|le |la )?(?:empereur |roi |comte |prince |seigneur )*"
for c,k,r in [
('PEO','fixed',r"<> (?:populaire|du peuple|des (?:pauvres|petites gens|paysans)|des gens du peuple)\b"),('PEO','leader',ld+r"pierre l"),
('C1101','date',r"<> de (?:l'an |l'ann[ée]e )?110[012]"),('C1101','fixed',r"<> (?:lombarde|des lombards)"),
('NOR','fixed',r"<> norv[ée]gienne"),('NOR','leader',ld+r"sigurd"),('BOH','leader',ld+r"bo[ée]+mond"),
('WEN','target',de+r"(?:wendes|slaves|v[ée]n[èe]des|obotrites)\b"),('LIV','target',de+r"livon\w+"),('PRU','target',de+r"pruss\w+"),
('NAV','target',de+r"(?:las )?navas"),('STE','target',de+r"stading\w*"),('ARA','target',de+r"arr?agon"),
('H6','fixed',r"<> (?:allemande|germanique|teutonique)\b"),('H6','people',r"<> des allemands"),('H6','leader',ld+r"henri (?:vi|6)\b"),('H6','date',r"<> de (?:l'an )?119[5678]"),
('C','target',de+r"(?:const?antinople|byzance|gr[eè]cs?|empire (?:grec|byzantin))"),('C','leader',ld+r"(?:baudouin|dandolo|villehardouin|boniface|ville-hardouin)"),('C','date',r"<> de (?:l'an )?120[234]"),
('ALB','fixed',r"<> (?:albigeoise|anti-albigeoise)|<> des albigeois"),('ALB','target',r"<> (?:\w+ )?(?:contre|en|sur) (?:les |l')?(?:h[ée]r[ée]tiques )?(?:albigeois|albigeoi\w|alb\w+|languedoc)|<> (?:du midi|de languedoc|du languedoc|m[ée]ridionale)"),('ALB','leader',ld+r"(?:simon )?(?:de )?montfort"),
('CH','fixed',r"<> d(?:es|'|’)? ?enfan[tsz]+"),
('D','target',de+r"dami[eè]t\w+"),('D','fixed',r"<> hongroise"),('D','leader',ld+r"(?:andr[ée]|jean de brienne|p[ée]lage)"),('D','date',r"<> de (?:l'an )?121[789]"),
('F','leader',ld+r"fr[ée]d[ée]ric,? (?:ii|2|second)"),('F','date',r"<> de (?:l'an )?122[789]"),('F','fixed',r"<> imp[ée]riale"),
('B','fixed',r"<> des (?:barons|seigneurs|barons fran)"),('B','leader',ld+r"(?:thibau[dt]|richard de cornou)"),('B','date',r"<> de (?:l'an )?12(?:39|40|41)"),
('SHE','fixed',r"<> des (?:pastoureaux|bergers|p[âa]tres)"),
('LX','leader',ld+r"(?:s(?:ain)?t?\.? ?louis|louis,? (?:ix|9))"),
('L1','target',r"<> (?:d'|d' |d’|en |contre l')[ée]gypte"),('L1','date',r"<> de (?:l'an )?12(?:48|49|50)"),
('L2','target',de+r"tunis\w*"),('L2','date',r"<> de (?:l'an )?1270"),
('E','leader',ld+r"[ée]douard"),('E','date',r"<> de (?:l'an )?127[12]"),
]: add(E,c,k,r)
E='German'
g=r"<> (?:\w+ )?(?:gegen|nach|von|wider|auf|vor|in) (?:die |das |den |der )?(?:\w+ )?"
gl=r"<> (?:des |der |unter |von )?(?:\w+ )?(?:kaisers? |k[öo]nigs? |grafen |prinzen |heiligen )*"
for c,k,r in [
('PEO','fixed',r"(?:volks|bauern|armen)<>|<> der armen"),('PEO','leader',gl+r"peters? (?:von|des|der) (?:amiens|einsied)"),
('C1101','date',r"<> (?:von|vom|des) (?:jahres? )?110[012]"),('C1101','fixed',r"lombard\w+ <>|<> der lombard"),
('NOR','fixed',r"norweg\w+ <>"),('NOR','leader',gl+r"sigurds?"),('BOH','leader',gl+r"boh?[ea]m\w+"),
('WEN','fixed',r"(?:wenden|slawen|slaven)[- ]?<>|wendische[nrs]* <>"),('WEN','target',g+r"(?:wenden|slawen|slaven|slavischen|obotriten)"),
('LIV','target',g+r"li[ve]\w*land"),('LIV','fixed',r"livl[äa]ndische\w* <>"),('PRU','target',g+r"preu[sß]+en"),('PRU','fixed',r"preu[sß]+en<>"),
('NAV','target',g+r"navas"),('STE','target',g+r"stedinge\w*"),('STE','fixed',r"stedinger ?<>"),('ARA','target',g+r"arag\w+"),
('H6','fixed',r"\bdeutsche[nrs]? <>"),('H6','people',r"<> der deutschen"),('H6','leader',gl+r"heinrichs? (?:des )?(?:vi\b|6|sechsten)|heinrichs? (?:vi\.?|des sechsten) <>"),('H6','date',r"<> (?:von|vom|des) (?:jahres? )?119[5678]"),
('C','target',g+r"(?:const?antinopel|konstantinopel|byzan\w+|griech\w+)"),('C','fixed',r"(?:lateinische\w*|venezianische\w*) <>"),('C','leader',gl+r"(?:balduins?|dandolos?|villehardouins?)"),('C','date',r"<> (?:von|vom|des) (?:jahres? )?120[234]"),
('ALB','fixed',r"albigenser[- ]?<>"),('ALB','target',g+r"(?:ketzer |ketzerischen )?albi\w+|<> gegen (?:die )?ketzer in"),
('CH','fixed',r"(?:kinder|knaben)[- ]?<>|<> (?:der|von) (?:kinder|knaben)"),
('D','target',g+r"dami[ea]t\w+|damiette-<>"),('D','leader',gl+r"(?:andreas|johanns? von brienne|pelagius)"),('D','date',r"<> (?:von|vom|des) (?:jahres? )?121[789]"),('D','fixed',r"ungarische\w* <>"),
('F','leader',gl+r"friedrichs? (?:des )?(?:ii|2|zweiten)|friedrichs? (?:ii\.?|des zweiten) <>"),('F','date',r"<> (?:von|vom|des) (?:jahres? )?122[789]"),
('B','fixed',r"<> der barone"),('B','leader',gl+r"(?:theobalds?|thibauts?|richards? von corn)"),('B','date',r"<> (?:von|vom|des) (?:jahres? )?12(?:39|40|41)"),
('SHE','fixed',r"hirten[- ]?<>|<> der (?:hirten|pastorellen)"),
('LX','leader',gl+r"(?:ludwigs?) (?:des |d\. ?)?(?:ix|9|heil|hl|neunten)|ludwigs (?:ix\.?|des heiligen) <>"),
('L1','target',g+r"[äaà]e?gypten"),('L1','date',r"<> (?:von|vom|des) (?:jahres? )?12(?:48|49|50)"),
('L2','target',g+r"tunis"),('L2','date',r"<> (?:von|vom|des) (?:jahres? )?1270"),
('E','leader',gl+r"eduards?"),
]: add(E,c,k,r)
E='Italian'
i=r"<> (?:\w+ )?(?:contro |contra |di |d'|in |a |ad |su |per )(?:gli |il |la |l'|i )?(?:\w+ )?"
il=r"<> (?:di |del |dell'|d'|sotto )(?:imperatore |re |conte |principe )*"
for c,k,r in [
('PEO','fixed',r"<> (?:popolare|dei poveri|dei pezzenti|del popolo|de' poveri)"),('PEO','leader',il+r"pi[ei]r?t?ro l'er"),
('C1101','date',r"<> del (?:l'anno )?110[012]"),('C1101','fixed',r"<> (?:lombarda|dei lombardi)"),
('NOR','fixed',r"<> norvegese"),('BOH','leader',il+r"boemondo"),
('WEN','target',i+r"(?:vendi|slavi|venedi)\b"),('LIV','target',i+r"livoni\w*"),('PRU','target',i+r"prussia\w*"),('NAV','target',i+r"navas"),('STE','target',i+r"steding\w+"),('ARA','target',i+r"arr?agon\w*"),
('H6','fixed',r"<> (?:tedesca|germanica|alemanna)"),('H6','people',r"<> (?:de'|dei) tedeschi"),('H6','leader',il+r"(?:arrigo|enrico) (?:vi|sesto)"),('H6','date',r"<> del 119[5678]"),
('C','target',i+r"(?:costantinopoli|bisanzio|bizanzio|greci|impero (?:greco|bizantino))"),('C','fixed',r"<> (?:latina|veneziana|dei veneziani)"),('C','leader',il+r"(?:baldovino|dandolo|bonifa\w+)"),('C','date',r"<> del 120[234]"),
('ALB','fixed',r"<> (?:albigese|degli albigesi)"),('ALB','target',r"<> (?:\w+ )?(?:contro|contra|negli|sugli) (?:gli )?(?:eretici )?albi\w+|<> (?:di|in) linguadoca"),
('CH','fixed',r"<> (?:de'|dei|di|degli) ?(?:fanciulli|bambini|ragazzi|giovinetti|innocenti)"),
('D','target',i+r"damiat\w+"),('D','leader',il+r"(?:andrea|giovanni di brienne)"),('D','date',r"<> del 121[789]"),
('F','leader',il+r"federi[cg]o,? (?:ii|2|secondo|di svevia)"),('F','date',r"<> del 122[789]"),
('B','fixed',r"<> (?:de'|dei) baroni"),('B','leader',il+r"(?:teobaldo|tebaldo|tibaldo|riccardo di corn)"),('B','date',r"<> del 12(?:39|40|41)"),
('SHE','fixed',r"<> (?:de'|dei) (?:pastor\w+)"),
('LX','leader',il+r"(?:san |s\. ?)?(?:luigi|lodovico) ?(?:ix|9|nono)?"),
('L1','target',r"<> (?:d'|in |contro l'|dell')egitto"),('L1','date',r"<> del 12(?:48|49|50)"),
('L2','target',i+r"tunisi"),('L2','date',r"<> del 1270"),
('E','leader',il+r"(?:edoardo|odoardo|eduardo)"),
]: add(E,c,k,r)
ORD=re.compile(r"\b(first|second|third|fourth|fifth|fifth|sixth|seventh|eighth|ninth|tenth|premi[èe]re|seconde|deuxi[èe]me|troisi[èe]me|quatri[èe]me|cinqui[èe]me|sixi[èe]me|septi[èe]me|huiti[èe]me|neuvi[èe]me|erste\w?|zweite\w?|dritte\w?|vierte\w?|f[üu]nfte\w?|sechste\w?|siebente\w?|siebte\w?|achte\w?|prima|seconda|terza|quarta|quinta|sesta|settima|ottava|[ivx]+e|\d(?:st|nd|rd|th|e))\b[ .]*(?:and last )?$")
def scan(a):
    path,iid,lang=a; out=[]
    if lang not in P: return out
    t=open(path,encoding='utf8').read()
    t=t.replace('ſ','s')
    t=re.sub(r"[-¬]\s*\n\s*","",t); t=re.sub(r"\s+"," ",t); t=t.replace('’',"'").replace('‘',"'"); lo=t.lower()
    if len(lo)!=len(t): lo=t=t.lower()
    rx=re.compile(W[lang].replace(r'\b(?:[kc]reu',r'(?:[kc]reu') if lang=='German' else W[lang])
    n=0
    for m in rx.finditer(lo):
        n+=1
        pre=lo[max(0,m.start()-70):m.start()]; post=lo[m.end():m.end()+90]
        s=pre+'<>'+post
        s=re.sub(r"[«»\"(),;:]"," ",s); s=re.sub(r"\s+"," ",s).replace("' ","'") if lang!='English' else re.sub(r"\s+"," ",s)
        o=ORD.search(pre.strip())
        for case,cls,p in P[lang]:
            mm=p.search(s)
            if mm and mm.start()<=s.find('<>')<=mm.end():
                out.append([iid,case,cls,mm[0][:80],o[1] if o else '',m.start(),t[max(0,m.start()-110):m.end()+130]])
    out.append([iid,'_N','count',n,'',len(t),''])
    return out
if __name__=='__main__':
    d,wj,o=sys.argv[1:4]
    j=json.load(open(wj)); jobs=[(f'{d}/{i}.txt',i,l) for i,l in j.items() if os.path.exists(f'{d}/{i}.txt')]
    jobs.sort(key=lambda a:-os.path.getsize(a[0]))
    with Pool(4) as p, open(o,'w',newline='') as f:
        c=csv.writer(f); c.writerow(['ia_id','case_id','class','match','ordinal_before','offset','context'])
        for r in p.imap_unordered(scan,jobs,chunksize=2): c.writerows(r)
