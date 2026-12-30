import json,re,unicodedata,sys
sys.path.insert(0,'/tmp/w/build')
exec(open('/tmp/w/build/fus_geo_get.py').read().split("L='SERVICE")[0])
def L(n): return [{k:v['value'] for k,v in b.items()} for b in json.load(open(O+n+'.json'))['results']['bindings']]
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
D=json.load(open('/tmp/w/build/data/fus_DATA.json'));deck=json.load(open('/tmp/w/src/vil/deck.json'))
EXTRA={'BJ':['Porto-Novo'],'ZA':['Le Cap','Bloemfontein'],'LK':['Colombo'],'BO':['La Paz'],'GQ':['Malabo'],'IL':['Jérusalem'],'PS':['Ramallah']}
capq={};miss=[]
rows=L('capitals')
for c in D['countries']:
    for name in [re.sub(r' \(.*\)','',c[3]['c'])]+EXTRA.get(c[0],[]):
        m=[r for r in rows if r['iso']==c[0] and norm(r['capLabel'])==norm(name)]
        if m: capq[c[0]+'|'+name]=m[0]['cap'].split('/')[-1]
        else: miss.append((c[0],name))
titles=[n for i,n in miss]
if titles:
    sq('captitles','SELECT ?t ?i ?s WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t. ?i wikibase:sitelinks ?s }'%' '.join('"%s"@fr'%t for t in titles))
    tq={r['t']:r['i'].split('/')[-1] for r in L('captitles')}
    for i,n in miss:
        if n in tq: capq[i+'|'+n]=tq[n]
        else: print('no capital',i,n)
json.dump(capq,open(O+'capq.json','w'))
ids=sorted(set(capq.values())|{x['q'] for x in deck['items']})
for k in range(0,len(ids),200):
    sq('cityinfo%d'%k,'SELECT ?i ?s (SAMPLE(?fr) AS ?f) (SAMPLE(?en) AS ?e) (MAX(?p) AS ?pop) (SAMPLE(?co) AS ?coord) (MAX(?h) AS ?alt) WHERE { VALUES ?i {%s} ?i wikibase:sitelinks ?s. OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?i rdfs:label ?en FILTER(lang(?en) IN ("en","mul"))} OPTIONAL{?i wdt:P1082 ?p} OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?i wdt:P2044 ?h} } GROUP BY ?i ?s'%' '.join('wd:'+i for i in ids[k:k+200]))
T={'mont':['Kilimandjaro','Kilauea','Mauna Loa','Puy de Dôme','Piton de la Fournaise','Soufrière (Guadeloupe)','Toubkal','Aneto','Mont Ventoux','Annapurna','Fitz Roy','Uluru','Puy de Sancy','Pic du Midi de Bigorre','Vignemale','Mont Nyiragongo','Fuji','Mauna Kea']}
for k,v in T.items():
    sq('extra_'+k,'SELECT ?t ?i ?s (MAX(?h) AS ?alt) WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t. ?i wikibase:sitelinks ?s OPTIONAL{?i wdt:P2044 ?h} } GROUP BY ?t ?i ?s'%' '.join('"%s"@fr'%t for t in v))
