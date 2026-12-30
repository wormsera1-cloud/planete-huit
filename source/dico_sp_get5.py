import sys,json,re,csv,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
from dico_sp_old import load
g=load()
titles=set(g['wcw'])|set(g['ballon'])|set(g['euro'])
for v in g['wc'].values(): titles|=v
s=g['L']
champs=set()
for k in ["List of French Open men's singles champions","List of Wimbledon gentlemen's singles champions","List of US Open men's singles champions","List of Australian Open men's singles champions"]:
    for a in re.findall(r'\{\{flag ?athlete\|((?:[^{}]|\{\{[^{}]*\}\})*)\}\}',s[k]): champs|=set(g['links'](a))
    champs|=set(re.findall(r'flagicon[^}]*\}\}\s*\'*\[\[([^\]|]+)',s[k]))
def t2q(ts,name):
    ts=sorted(ts);out=[]
    for i in range(0,len(ts),150):
        b=ts[i:i+150]
        out+=sparql('SELECT ?n ?p ?s ?y ?occ WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?p. ?p wikibase:sitelinks ?s. OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} OPTIONAL{?p wdt:P106 ?occ FILTER(?occ IN (wd:Q937857,wd:Q10833314))} }'%' '.join(json.dumps(x,ensure_ascii=False)+'@en' for x in b),f'{name}_{i}')
    return out
a=t2q(titles,'t2q_f');b=t2q(champs,'t2q_t')
print(len(titles),len({r['n'] for r in a}),len(champs),len({r['n'] for r in b}))
print([t for t in titles if t not in {r['n'] for r in a}][:60])
S=json.load(open(RAW+'f_sel.json'))
batched(set(S)|{r['p'] for r in a},300,'SELECT ?p ?n WHERE { VALUES ?p {@V} ?a schema:about ?p; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?n }','f_en')
LB='OPTIONAL{?c rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?c rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?c rdfs:label ?mul FILTER(lang(?mul)="mul")}'
cl=sparql('SELECT DISTINCT ?c ?s ?fr ?en ?mul ?z WHERE { VALUES ?t {wd:Q476028 wd:Q94579592} ?c wdt:P31 ?t; wikibase:sitelinks ?s. FILTER(?s>=30) OPTIONAL{?c wdt:P17 ?z} '+LB+' }','clubs_world')
fr=sparql('SELECT DISTINCT ?c ?s ?fr ?en ?mul ?z WHERE { VALUES ?t {wd:Q476028 wd:Q94579592} ?c wdt:P31 ?t; wikibase:sitelinks ?s; wdt:P17 wd:Q142. FILTER(?s>=8) BIND(wd:Q142 AS ?z) '+LB+' }','clubs_fr8')
print('clubs',len(cl),len(fr))
have=set()
for f in __import__('glob').glob(RAW+'f_club_*.json'): have|={r['c'] for r in json.load(open(f))}
new={r['c'] for r in cl+fr}-have
batched(new,300,'SELECT ?c ?k ?v WHERE { VALUES ?c {@V} { ?c wdt:P31 ?v BIND("t" AS ?k) } UNION { ?c wdt:P17 ?v BIND("z" AS ?k) } UNION { ?c rdfs:label ?v FILTER(lang(?v)="fr") BIND("fr" AS ?k) } UNION { ?c rdfs:label ?v FILTER(lang(?v)="en") BIND("en" AS ?k) } UNION { ?c rdfs:label ?v FILTER(lang(?v)="mul") BIND("mul" AS ?k) } UNION { ?c skos:altLabel ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } UNION { ?c wikibase:sitelinks ?v BIND("s" AS ?k) } }','f_club')
# F1 : fiches des pilotes partants manquantes
import glob,urllib.request,os,concurrent.futures as cf
st=set()
for f in glob.glob('/tmp/w/src/f1/raw/seasons/*/races/*/race-results.yml'):
    for r in g['rows'](f):
        if r['position'] not in('DNS','DNQ','DNPQ','DNP','EX'): st.add(r['driverId'])
print('partants',len(st))
def yml(d):
    for p in ('/tmp/w/src/f1/raw/drivers/','/tmp/w/src/fus/cache_sp/yml/drivers/',RAW+'f1_'):
        if os.path.exists(p+d+'.yml'): return
    for i in range(5):
        try:
            x=urllib.request.urlopen(urllib.request.Request('https://raw.githubusercontent.com/f1db/f1db/main/src/data/drivers/'+d+'.yml',headers={'User-Agent':UA}),timeout=40).read()
            open(RAW+'f1_'+d+'.yml','wb').write(x);return
        except Exception as e: time.sleep(3*(i+1))
    print('yml manquant',d)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(yml,sorted(st)))
