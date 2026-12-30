# autres clubs français faisant l'objet d'une question, et fiches des joueurs en plus
import sys,json,glob,os
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
CL={'rei':'Stade de Reims','bre':'Stade Brestois 29','cae':'Stade Malherbe Caen','hac':'Le Havre AC','bas':'SC Bastia','lor':'FC Lorient','ang':'Angers SCO','gui':'En Avant Guingamp','tro':'ES Troyes AC','acn':'AS Nancy Lorraine'}
r=sparql('SELECT ?n ?x WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x }'%' '.join(json.dumps(v)+'@en' for v in CL.values()),'sq2_ids')
n2q={x['n']:x['x'] for x in r};QID={k:n2q.get(v) for k,v in CL.items()};print(QID)
S={}
for k,q in QID.items():
    if not q: continue
    x=sparql('SELECT DISTINCT ?p ?s ?y WHERE { ?p p:P54/ps:P54 wd:%s; wikibase:sitelinks ?s. FILTER(?s>=6) FILTER NOT EXISTS{?p wdt:P21 wd:Q6581072} OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} }'%q,'sq_'+k)
    print(k,len(x),flush=True)
    for a in x:
        y=int(a.get('y',0));s=int(a['s'])
        if not(y and y<1955) or s>=22: S[a['p']]=s
json.dump({k:v for k,v in QID.items() if v},open(RAW+'sq2_qid.json','w'))
def load(p):
    o=[]
    for f in glob.glob(RAW+p): o+=json.load(open(f))
    return o
sel=json.load(open(RAW+'f_sel2.json'))
have={r['p'] for r in load('f_att_*.json')}
new=set(S)-have;print('nouveaux',len(new))
for p,s in S.items(): sel[p]=s
batched(new,300,'SELECT ?p ?c WHERE { VALUES ?p {@V} ?p p:P54/ps:P54 ?c }','f_p54')
batched(new,350,'SELECT ?p ?k ?v WHERE { VALUES ?p {@V} { ?p wdt:P569 ?v BIND("b" AS ?k) } UNION { ?p wdt:P413 ?v BIND("pos" AS ?k) } UNION { ?p wdt:P1532 ?v BIND("sp" AS ?k) } UNION { ?p wdt:P27 ?v BIND("nat" AS ?k) } UNION { ?p wdt:P21 ?v BIND("sex" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="fr") BIND("fr" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="en") BIND("en" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="mul") BIND("mul" AS ?k) } UNION { ?p skos:altLabel ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } UNION { ?p wdt:P1449 ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } }','f_att')
json.dump(sel,open(RAW+'f_sel2.json','w'))
print('sel',len(sel))
