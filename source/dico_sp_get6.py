# requêtes complémentaires (basket, clubs, rugby, stades, cyclisme, postes)
import sys,json,glob,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
LB='OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?p rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?p rdfs:label ?mul FILTER(lang(?mul)="mul")}'
r=sparql('SELECT DISTINCT ?id WHERE { ?p wdt:P2685 ?id; wdt:P1532|wdt:P27 wd:Q142 }','bas_fr');print('fr nba',len(r))
def load(p):
    o=[]
    for f in glob.glob(RAW+p): o+=json.load(open(f))
    return o
pos={x['v'] for x in load('f_att_*.json') if x['k']=='pos' and x['v'][0]=='Q'}
batched(pos,200,'SELECT ?x ?l WHERE { VALUES ?x {@V} ?x rdfs:label ?l FILTER(lang(?l)="en") }','pos_lab')
C=load('clubs_world.json')+load('clubs_fr8.json')
cz={x['z'] for x in C if x.get('z','').startswith('Q')}
sparql('SELECT ?x ?c WHERE { VALUES ?x {%s} ?x wdt:P297 ?c }'%' '.join('wd:'+x for x in cz),'cz')
uk={x['c'] for x in C if x.get('z')=='Q145'}
# rugby : sélections étrangères
T=sparql('SELECT ?n ?x WHERE { VALUES ?n {"New Zealand national rugby union team"@en "South Africa national rugby union team"@en "England national rugby union team"@en} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x }','rug_teams')
for t in T:
    k=t['n'].split()[0]
    print(k,len(sparql('SELECT DISTINCT ?p ?s ?y '+'?fr ?en ?mul WHERE { ?p p:P54/ps:P54 wd:%s; wikibase:sitelinks ?s. FILTER(?s>=8) OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} '%t['x']+LB+' }','rug_'+k)))
print(len(sparql('SELECT ?p ?y ?k WHERE { ?p p:P54/ps:P54 wd:Q518116. OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} OPTIONAL{?p wdt:P413 ?k} }','rug_fr_att')))
Q='SELECT DISTINCT ?p ?s ?z ?cap ?fr ?en ?mul WHERE { VALUES ?t {wd:Q483110 wd:Q1154710 wd:Q1076486 wd:Q589481 wd:Q641226} ?p wdt:P31 ?t; wdt:P17 wd:Q142; wikibase:sitelinks ?s. BIND("FR" AS ?z) FILTER(?s>=3) OPTIONAL{?p wdt:P1083 ?cap} '+LB+' }'
print('stades fr',len(sparql(Q,'stades_fr')))
w={r['w'] for r in load('tdf_yellow.json')+load('tdf3.json')+load('tdf2.json')}
batched(w,200,'SELECT ?p ?s ?fr ?en ?mul ?sp WHERE { VALUES ?p {@V} ?p wikibase:sitelinks ?s. OPTIONAL{?p wdt:P27 ?sp} '+LB+' }','tdfw3')
y=sorted(int(r['y']) for r in load('tdf_yellow.json'))
print('manquent',[a for a in range(1903,2027) if a not in y and not(1915<=a<=1918 or 1940<=a<=1946)],[a for a,n in collections.Counter(y).items() if n>1])
