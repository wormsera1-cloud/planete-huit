import sys
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
r=sparql('SELECT ?x ?s ?fr ?en ?mul ?z WHERE { wd:Q50602 wdt:P115 ?x. ?x wikibase:sitelinks ?s; wdt:P17/wdt:P297 ?z. OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?x rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?x rdfs:label ?mul FILTER(lang(?mul)="mul")} }','extra_stades_mc')
print(r)
