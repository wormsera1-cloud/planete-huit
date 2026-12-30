# sélection des footballeurs et collecte de leurs fiches (P54, attributs, libellés, pays des sélections)
import sys,json,glob,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
FRK='psg om ol mon ase bor nan lil ren nic len tfc mtp str aux soc met'.split()
def load(p): 
    o=[]
    for f in glob.glob(RAW+p): o+=json.load(open(f))
    return o
S={};Y={};fr=set();fo=set()
for k in json.load(open(RAW+'sq_qid.json')):
    for r in load(f'sq_{k}.json'):
        S[r['p']]=int(r['s']);Y[r['p']]=int(r.get('y',0));(fr if k in FRK else fo).add(r['p'])
base={r['p']:int(r['s']) for r in load('f_base.json')}
frint={r['p'] for r in load('f_frint.json')}
for r in load('f_frint.json'): S[r['p']]=int(r['s'])
old=json.load(open('/tmp/w/src/fus/cache_sp/sel2.json'))['F']
def ok(p):
    y=Y[p];s=S[p]
    if y and y<1955: return s>=22
    return s>=6 if p in fr else s>=12
sel={p for p in fr|fo if ok(p)}|frint|{p for p,v in base.items() if v>=30}|{r['q'] for r in old}
for p,v in base.items(): S.setdefault(p,v)
for r in old: S.setdefault(r['q'],int(r['sl']))
json.dump({p:S[p] for p in sel},open(RAW+'f_sel2.json','w'))
print('sel',len(sel),flush=True)
done={r['p'] for r in load('f_att_*.json')}
new=sel-done
print('nouveaux',len(new),flush=True)
batched(new,300,'SELECT ?p ?c WHERE { VALUES ?p {@V} ?p p:P54/ps:P54 ?c }','f_p54')
batched(new,350,'SELECT ?p ?k ?v WHERE { VALUES ?p {@V} { ?p wdt:P569 ?v BIND("b" AS ?k) } UNION { ?p wdt:P413 ?v BIND("pos" AS ?k) } UNION { ?p wdt:P1532 ?v BIND("sp" AS ?k) } UNION { ?p wdt:P27 ?v BIND("nat" AS ?k) } UNION { ?p wdt:P21 ?v BIND("sex" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="fr") BIND("fr" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="en") BIND("en" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="mul") BIND("mul" AS ?k) } UNION { ?p skos:altLabel ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } UNION { ?p wdt:P1449 ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } }','f_att')
NT=sparql('SELECT ?t ?fr ?en ?z WHERE { ?t wdt:P31 wd:Q6979593. OPTIONAL{?t wdt:P17/wdt:P297 ?z} OPTIONAL{?t rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?t rdfs:label ?en FILTER(lang(?en)="en")} }','natteams')
print('équipes nationales',len(NT))
