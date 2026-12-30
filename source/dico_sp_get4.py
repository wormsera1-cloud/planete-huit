import sys,json,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
r=sparql('SELECT ?w ?y WHERE { ?e wdt:P31 wd:Q33881; wdt:P585|wdt:P580 ?d; p:P1346 ?st. ?st ps:P1346 ?w; ?q wd:Q20882667. BIND(YEAR(?d) AS ?y) }','tdf_yellow')
ys={int(x['y']) for x in r};print(len(r),len(ys),len({x['w'] for x in r}),'manquent',[y for y in range(1903,2027) if y not in ys and not (1915<=y<=1918 or 1940<=y<=1946)])
batched({x['w'] for x in r},200,'SELECT ?p ?s ?fr ?en ?mul ?sp WHERE { VALUES ?p {@V} ?p wikibase:sitelinks ?s. OPTIONAL{?p wdt:P27 ?sp} OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?p rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?p rdfs:label ?mul FILTER(lang(?mul)="mul")} }','tdfw2')
