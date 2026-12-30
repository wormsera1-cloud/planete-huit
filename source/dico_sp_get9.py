# sports ajoutés, clubs anglais, stades français, XV de France
import sys,json
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
from dico_sp_sports import EXTRA
LB='OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?p rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?p rdfs:label ?mul FILTER(lang(?mul)="mul")}'
r=sparql('SELECT ?n ?s WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?s }'%' '.join(json.dumps(a[1],ensure_ascii=False)+'@en' for a in EXTRA),'sports_extra')
print('sports',len(r),[a[1] for a in EXTRA if a[1] not in {x['n'] for x in r}])
C=json.load(open(RAW+'clubs_world.json'))
uk={x['c'] for x in C if x.get('z')=='Q145'}
v=' '.join('wd:'+x for x in uk)
r=sparql('SELECT DISTINCT ?c ?n WHERE { VALUES ?c {%s} VALUES ?n {wd:Q21 wd:Q22 wd:Q25 wd:Q26} { ?c wdt:P159/wdt:P131* ?n } UNION { ?c wdt:P131+ ?n } UNION { ?c wdt:P115/wdt:P131+ ?n } }'%v,'uk_nations')
print('uk',len(uk),len({x['c'] for x in r}))
r=sparql('SELECT DISTINCT ?p ?s ?cap '+'?fr ?en ?mul WHERE { { ?p wdt:P31/wdt:P279* wd:Q483110; wdt:P17 wd:Q142 } UNION { ?c wdt:P31 wd:Q476028; wdt:P17 wd:Q142; wdt:P115 ?p } ?p wikibase:sitelinks ?s. FILTER(?s>=6) OPTIONAL{?p wdt:P1083 ?cap} '+LB+' }','stades_fr2')
print('stades',len({x['p'] for x in r}))
r=sparql('SELECT DISTINCT ?p ?s ?y ?fr ?en ?mul WHERE { ?p p:P54/ps:P54 wd:Q518116; wikibase:sitelinks ?s. OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} '+LB+' }','rug_fr_all')
print('xv',len({x['p'] for x in r}))
