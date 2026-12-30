import sys;sys.path.insert(0,'/tmp/w/build')
import glob,os,time
from wd import q
R={}
for f in glob.glob('b/*.tsv'):
    for l in open(f).read().split('\n')[1:]:
        if l: x,n,s=l.split('\t'); s=int(s.split('^')[0].strip('"')); R[x]=(n.strip('"'),s)
L=[x for x in R if R[x][1]>=35]; print(len(R),len(L),[sum(1 for x in R.values() if x[1]>=k) for k in(40,50,60,80)])
os.makedirs('c',exist_ok=True)
for i in range(0,len(L),400):
    v=' '.join(L[i:i+400])
    for t,sp in {'a':'SELECT ?x ?fr ?l (SAMPLE(?st) AS ?iu) (SAMPLE(?im) AS ?img) WHERE { VALUES ?x {%s} OPTIONAL{?x rdfs:label ?l FILTER(lang(?l)="fr")} OPTIONAL{?a schema:about ?x; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?fr} OPTIONAL{?x wdt:P141 ?st} OPTIONAL{?x wdt:P18 ?im} } GROUP BY ?x ?fr ?l',
      'n':'SELECT ?x ?cn WHERE { VALUES ?x {%s} ?x wdt:P1843 ?cn FILTER(lang(?cn)="fr")}',
      'm':'SELECT ?x ?ps ?a ?u ?pt WHERE { VALUES ?x {%s} VALUES (?ps ?pv){(p:P2050 psv:P2050)(p:P2052 psv:P2052)(p:P2048 psv:P2048)(p:P2043 psv:P2043)} ?x ?ps ?st. ?st ?pv ?q. ?q wikibase:quantityAmount ?a; wikibase:quantityUnit ?u. OPTIONAL{?st pq:P518 ?pt} }'}.items():
        f=f'c/{t}{i}.tsv'
        if not(os.path.exists(f) and os.path.getsize(f)>40): print(f,q(sp%v,f)); time.sleep(1)
