# collecte footballeurs
import sys,json,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
base=sparql('SELECT ?p ?s WHERE { ?p wdt:P106 wd:Q937857; wikibase:sitelinks ?s. FILTER(?s>=28) }','f_base')
nt=sparql('SELECT ?t ?l ?g WHERE { ?t wdt:P31 wd:Q6979593; wdt:P17 wd:Q142. OPTIONAL{?t rdfs:label ?l FILTER(lang(?l)="fr")} }','f_frteams')
print(nt)
frm=sparql('SELECT DISTINCT ?p ?s WHERE { ?p p:P54/ps:P54 wd:Q47774; wikibase:sitelinks ?s }','f_frint')
frw=sparql('SELECT DISTINCT ?p ?s WHERE { ?t wdt:P31 wd:Q6979593; wdt:P17 wd:Q142; rdfs:label ?l. FILTER(lang(?l)="fr" && CONTAINS(?l,"féminine") && !CONTAINS(?l,"moins") && !CONTAINS(?l,"militaire")) ?p p:P54/ps:P54 ?t; wikibase:sitelinks ?s }','f_frintw')
# clubs français notables
fc=sparql('SELECT ?c ?s ?l WHERE { ?c wdt:P31 wd:Q476028; wdt:P17 wd:Q142; wikibase:sitelinks ?s. FILTER(?s>=18) OPTIONAL{?c rdfs:label ?l FILTER(lang(?l)="fr")} }','f_frclubs')
print('clubs fr',len(fc))
l1=[]
ids=[x['c'] for x in fc]
l1=batched(ids,8,'SELECT DISTINCT ?p ?s WHERE { VALUES ?c {@V} ?p wdt:P54 ?c; wdt:P106 wd:Q937857; wikibase:sitelinks ?s; wdt:P569 ?d. FILTER(?s>=15 && YEAR(?d)>=1955) }','f_l1')
print(len(base),len(frm),len(frw),len({x['p'] for x in l1}))
frwf=sparql('SELECT DISTINCT ?p ?s WHERE { ?p wdt:P106 wd:Q937857; wdt:P21 wd:Q6581072; wdt:P27 wd:Q142; wikibase:sitelinks ?s. FILTER(?s>=14) }','f_frwomen')
old=json.load(open('/tmp/w/src/fus/sp.json'));sel2=json.load(open('/tmp/w/src/fus/cache_sp/sel2.json'))
S={}
for r in base+frm+frwf+l1: S[r['p']]=int(r['s'])
for r in sel2['F']: S.setdefault(r['q'],int(r['sl']))
FRM={r['p'] for r in frm};L1={r['p'] for r in l1};OLD={r['q'] for r in sel2['F']};FW={r['p'] for r in frwf}
sel=sorted({q for q,s in S.items() if s>=38 or q in FRM or q in FW or q in OLD or (q in L1 and s>=24)})
json.dump({q:S[q] for q in sel},open(RAW+'f_sel.json','w'))
print('sel',len(sel))
P54=batched(sel,250,'SELECT ?p ?c ?b ?e ?m WHERE { VALUES ?p {@V} ?p p:P54 ?st. ?st ps:P54 ?c. OPTIONAL{?st pq:P580 ?b} OPTIONAL{?st pq:P582 ?e} OPTIONAL{?st pq:P1350 ?m} }','f_p54')
ATT=batched(sel,300,'SELECT ?p ?k ?v WHERE { VALUES ?p {@V} { ?p wdt:P569 ?v BIND("b" AS ?k) } UNION { ?p wdt:P413 ?v BIND("pos" AS ?k) } UNION { ?p wdt:P1532 ?v BIND("sp" AS ?k) } UNION { ?p wdt:P27 ?v BIND("nat" AS ?k) } UNION { ?p wdt:P166 ?v BIND("aw" AS ?k) } UNION { ?p wdt:P21 ?v BIND("sex" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="fr") BIND("fr" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="en") BIND("en" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="mul") BIND("mul" AS ?k) } UNION { ?p skos:altLabel ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } UNION { ?p wdt:P1449 ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } }','f_att')
C=sorted({r['c'] for r in P54 if r['c'][0]=='Q'})
print('équipes',len(C))
CI=batched(C,300,'SELECT ?c ?k ?v WHERE { VALUES ?c {@V} { ?c wdt:P31 ?v BIND("t" AS ?k) } UNION { ?c wdt:P17 ?v BIND("z" AS ?k) } UNION { ?c rdfs:label ?v FILTER(lang(?v)="fr") BIND("fr" AS ?k) } UNION { ?c rdfs:label ?v FILTER(lang(?v)="en") BIND("en" AS ?k) } UNION { ?c rdfs:label ?v FILTER(lang(?v)="mul") BIND("mul" AS ?k) } UNION { ?c skos:altLabel ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } UNION { ?c wikibase:sitelinks ?v BIND("s" AS ?k) } UNION { ?c wdt:P118 ?v BIND("lg" AS ?k) } UNION { ?c wdt:P2094 ?v BIND("cat" AS ?k) } UNION { ?c wdt:P361|wdt:P749 ?v BIND("part" AS ?k) } }','f_club')
ty=sorted({r['v'] for r in CI if r['k'] in('t','z','cat')}|{r['v'] for r in ATT if r['k'] in('pos','sp','nat','aw')})
ty=[x for x in ty if x.startswith('Q')]
batched(ty,400,'SELECT ?x ?l ?c WHERE { VALUES ?x {@V} OPTIONAL{?x rdfs:label ?l FILTER(lang(?l)="en")} OPTIONAL{?x wdt:P297 ?c} }','lab')
print('ok')
