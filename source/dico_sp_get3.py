import sys,json
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
LB='OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?p rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?p rdfs:label ?mul FILTER(lang(?mul)="mul")}'
e=sparql('SELECT ?e ?w ?y WHERE { ?e wdt:P3450 wd:Q33881; wdt:P1346 ?w. OPTIONAL{?e wdt:P585|wdt:P580 ?d BIND(YEAR(?d) AS ?y)} }','tdf2')
w={r['w'] for r in e};print('tdf',len(e),len(w),sorted({int(r['y']) for r in e if r.get('y')}))
batched(w,200,'SELECT ?p ?s ?fr ?en ?mul ?sp WHERE { VALUES ?p {@V} ?p wikibase:sitelinks ?s. OPTIONAL{?p wdt:P1532|wdt:P27 ?sp} '+LB+' }','tdfw')
X=sparql('SELECT DISTINCT ?p ?s ?fr ?en ?mul WHERE { ?p p:P54/ps:P54 wd:Q518116; wikibase:sitelinks ?s. FILTER(?s>=4) '+LB+' }','rug_fr')
print('xv',len(X))
