import sys
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
r=sparql('SELECT ?x ?l WHERE { VALUES ?x {wd:Q1277549 wd:Q1344163 wd:Q19500 wd:Q2701714 wd:Q730809} ?x rdfs:label ?l FILTER(lang(?l)="en") }','dbg_lab')
print(r)
r=sparql('SELECT ?p ?c ?l ?rank WHERE { VALUES ?p {wd:Q27927442 wd:Q27978968} ?p p:P54 ?s. ?s ps:P54 ?c; wikibase:rank ?rank. ?c rdfs:label ?l FILTER(lang(?l)="en") }','dbg_p54')
for x in r: print(x)
