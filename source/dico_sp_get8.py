# tennis : candidats tirés de TML puis fiches Wikidata par identifiant ATP (P536)
import sys,csv,json,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
T=collections.defaultdict(lambda:dict(rank=9999,w=set(),fin=set(),y=set()))
SL={'australian':'australianopenresult','roland':'frenchopenresult','french':'frenchopenresult','wimbledon':'wimbledonresult','us open':'usopenresult','us chps':'usopenresult'}
for y in range(1968,2027):
    for r in csv.DictReader(open(f'/tmp/w/src/ten/raw/{y}.csv',encoding='utf-8')):
        for side in('winner','loser'):
            i=r[side+'_id'];d=T[i];d['nom']=r[side+'_name'];d['ioc']=r[side+'_ioc'];d['y'].add(y)
            if r[side+'_hand'] in('L','R'): d['hand']=r[side+'_hand']
            k=r[side+'_rank']
            if k.isdigit() and int(k)>0: d['rank']=min(d['rank'],int(k))
        if r['tourney_level']=='G' and r['round']=='F':
            key=next((v for k,v in SL.items() if k in r['tourney_name'].lower()),None)
            if not key: print('grand chelem ?',r['tourney_name']);continue
            T[r['winner_id']]['w'].add(key);T[r['winner_id']]['fin'].add(key);T[r['loser_id']]['fin'].add(key)
cand={i:d for i,d in T.items() if d['rank']<=50 or (d['ioc']=='FRA' and d['rank']<=100) or d['fin']}
print('candidats',len(cand))
json.dump({i:dict(d,w=sorted(d['w']),fin=sorted(d['fin']),y=sorted(d['y'])) for i,d in cand.items()},open(RAW+'ten_cand.json','w'),ensure_ascii=False)
ids=sorted(cand)
for n in range(0,len(ids),250):
    v=' '.join(f'"{i.lower()}" "{i}"' for i in ids[n:n+250])
    sparql('SELECT ?id ?s ?fr ?en ?mul (YEAR(?d) AS ?y) WHERE { VALUES ?id {'+v+'} ?p wdt:P536 ?id; wikibase:sitelinks ?s. OPTIONAL{?p wdt:P569 ?d} OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?p rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?p rdfs:label ?mul FILTER(lang(?mul)="mul")} }',f'ten_atp_{n}')
