#!/usr/bin/env python3
"""Derniers compléments (cache) : codes INSEE, voisins des États US, eaux des îles, massifs, capitales au bord de l'eau."""
import json
exec(open('/tmp/w/build/dico_geo_get.py').read().split("if __name__")[0])
exec(open('/tmp/w/build/dico_geo_lib.py').read().replace('def qid','def _qid'))
def G2(k): return G(k)
fr={qid(r['i']) for r in G('pinfo')+G('cinfo') if 'FR' in r.get('cs','').split()}
batch('insee',fr,'SELECT ?i ?c WHERE { VALUES ?i {IDS} ?i wdt:P374 ?c }',350)
st=[qid(r['i']) for r in G('n_usstate')]
batch('usnb',st,'SELECT ?i ?n WHERE { VALUES ?i {IDS} ?i wdt:P47 ?n }',60)
w={qid(x) for r in G('n_isle') for x in r.get('waters','').split()}
batch('waters',w,'SELECT ?i ?fr ?t WHERE { VALUES ?i {IDS} OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?i wdt:P31 ?t} }',300)
rg={qid(x) for r in G('n_mount') for x in r.get('ranges','').split()}
batch('massifs',rg,'SELECT DISTINCT ?i ?root WHERE { VALUES ?i {IDS} VALUES ?root {wd:Q1286 wd:Q5451 wd:Q12431 wd:Q5456} ?i (wdt:P4552|wdt:P361)* ?root }',150)
capq=json.load(open('/tmp/w/build/data/fusgeo/capq.json'))
batch('capeau',capq.values(),'SELECT ?i ?w WHERE { VALUES ?i {IDS} ?i wdt:P206 ?w }',250)
T=['Navarre','Îles Baléares']
sq('esplus','SELECT ?t ?i ?s WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t. ?i wikibase:sitelinks ?s }'%' '.join(json.dumps(t,ensure_ascii=False)+'@fr' for t in T))
print('FIN4')
