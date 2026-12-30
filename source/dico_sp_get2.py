import sys,json,re
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
LB='OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?p rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?p rdfs:label ?mul FILTER(lang(?mul)="mul")}'
sparql('SELECT ?p ?s ?id ?fr ?en ?mul WHERE { ?p wdt:P2685 ?id; wikibase:sitelinks ?s. '+LB+' }','bas_ids')
sparql('SELECT ?p ?s ?fr ?en ?mul WHERE { ?p wdt:P106 wd:Q10841764; wikibase:sitelinks ?s. '+LB+' }','f1_ids')
sparql('SELECT ?p ?s ?fr ?en ?mul (YEAR(?d) AS ?y) WHERE { ?p wdt:P106 wd:Q10833314; wdt:P21 wd:Q6581097; wikibase:sitelinks ?s. FILTER(?s>=6) OPTIONAL{?p wdt:P569 ?d} '+LB+' }','ten_ids')
# Tour de France
e=sparql('SELECT ?e ?l ?w ?y WHERE { ?e wdt:P3450|wdt:P31|wdt:P361 wd:Q33881; wdt:P1346 ?w. OPTIONAL{?e wdt:P585|wdt:P580 ?d BIND(YEAR(?d) AS ?y)} OPTIONAL{?e rdfs:label ?l FILTER(lang(?l)="fr")} }','tdf_win')
print('tdf',len(e),len({r['w'] for r in e}),len({r.get('y') for r in e}))
CY=sparql('SELECT ?p ?s ?fr ?en ?mul ?sp WHERE { ?p wdt:P106 wd:Q2309784; wdt:P21 wd:Q6581097; wikibase:sitelinks ?s; wdt:P27 wd:Q142. FILTER(?s>=12) '+LB+' }','cyc_fr')
CY2=sparql('SELECT ?p ?s ?fr ?en ?mul WHERE { ?p wdt:P106 wd:Q2309784; wdt:P21 wd:Q6581097; wikibase:sitelinks ?s. FILTER(?s>=30) '+LB+' }','cyc_int')
print('cyc',len(CY),len(CY2))
# rugby
r=sparql('SELECT ?t ?l WHERE { ?t rdfs:label "équipe de France de rugby à XV"@fr. BIND("x" AS ?l) }','rug_team')
print(r)
R=sparql('SELECT DISTINCT ?p ?s ?fr ?en ?mul WHERE { ?p wdt:P106 wd:Q14089670; wikibase:sitelinks ?s. FILTER(?s>=14) '+LB+' }','rug_int')
print('rug',len(R))
st=sparql('SELECT ?p ?s ?fr ?en ?mul ?z ?cap WHERE { ?p wdt:P31/wdt:P279* wd:Q483110; wikibase:sitelinks ?s; wdt:P17/wdt:P297 ?z; wdt:P1083 ?cap. FILTER(?s>=15) '+LB+' }','stades')
print('stades',len(st))
