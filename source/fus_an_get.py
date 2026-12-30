# cache Wikipédia (en) pour les fiches et La fusée animaux -> /tmp/w/src/an/wiki/
import json,subprocess,time,os,re,sys
sys.path.insert(0,'/tmp/w/build')
W='/tmp/w/src/an/wiki/'; UA='planete-huit-build/1.0'
def get(url,data):
    a=['curl','-s','-m','60','-A',UA,url]
    for k,v in data.items(): a+=['--data-urlencode',f'{k}={v}']
    for i in range(5):
        r=subprocess.run(a,capture_output=True,text=True)
        try: return json.loads(r.stdout)
        except Exception: time.sleep(10*(i+1))
    raise SystemExit('échec '+str(data)[:100])
def animals():
    A={}
    for dk in json.load(open('/tmp/w/src/an/decks.json')):
        for q,n,z,m in dk['items']: A.setdefault(q,dict(q=q,n=n,z=z,la=m['la'],c=m['c']))
    return A
A=animals()
if not os.path.exists(W+'titles.json'):
    sp='SELECT ?x ?t ?s WHERE{VALUES ?x{%s} ?x wikibase:sitelinks ?s. OPTIONAL{?a schema:about ?x; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?t}}'%' '.join('wd:'+q for q in A)
    r=get('https://query.wikidata.org/sparql',{'query':sp,'format':'json'})
    T={}
    for b in r['results']['bindings']:
        T[b['x']['value'].split('/')[-1]]=[b.get('t',{}).get('value'),int(b['s']['value'])]
    json.dump(T,open(W+'titles.json','w'))
T=json.load(open(W+'titles.json'))
def page(title,f):
    if os.path.exists(W+f): return
    r=get('https://en.wikipedia.org/w/api.php',dict(action='query',format='json',prop='extracts',explaintext=1,redirects=1,titles=title))
    p=list(r['query']['pages'].values())[0]
    open(W+f,'w').write(p.get('extract',''));time.sleep(3)
def wikitext(title,f):
    if os.path.exists(W+f): return
    r=get('https://en.wikipedia.org/w/api.php',dict(action='query',format='json',prop='revisions',rvprop='content',rvslots='main',redirects=1,titles=title))
    p=list(r['query']['pages'].values())[0]
    open(W+f,'w').write(p['revisions'][0]['slots']['main']['*'] if 'revisions' in p else '');time.sleep(3)
LISTS=['List of mammals of metropolitan France','List of birds of metropolitan France','List of reptiles of metropolitan France','List of birds of France','List of mammals of France','List of reptiles of France',
 'List of mammals of Australia','List of birds of Australia','List of reptiles of Australia','List of mammals of Madagascar','List of birds of Madagascar',
 'List of birds of Great Britain','List of mammals of Great Britain','List of monotremes and marsupials of Australia','List of bats of Australia','List of rodents of Australia','List of marine mammals of Australia','List of placental mammals introduced to Australia',
 'List of snakes of Australia','List of lizards of Australia','List of mammals of India','List of birds of India','List of mammals of Japan','List of birds of Japan',
 'List of mammals of Canada','List of birds of Canada','List of mammals of Brazil','List of birds of Brazil','List of mammals of China','List of birds of China']
for l in LISTS: wikitext(l,'L_'+l.replace(' ','_')+'.txt')
print('listes ok',flush=True)
# introductions : par lots de 20 titres
if not os.path.exists(W+'intros.json'):
    I={}; L=list(A)
    for i in range(0,len(L),20):
        titles={q:(T.get(q,[None])[0] or A[q]['la']) for q in L[i:i+20]}
        r=get('https://en.wikipedia.org/w/api.php',dict(action='query',format='json',prop='extracts',explaintext=1,exintro=1,exlimit=20,redirects=1,titles='|'.join(titles.values())))['query']
        m={x['from']:x['to'] for k in('normalized','redirects') for x in r.get(k,[])}
        P={p['title']:p.get('extract','') for p in r['pages'].values()}
        for q,t in titles.items():
            while t in m: t=m[t]
            I[q]=P.get(t,'')
        time.sleep(3)
    json.dump(I,open(W+'intros.json','w'),ensure_ascii=False)
print('intros ok')
# textes complets (wikicode), par lots de 20 titres
if not os.path.exists(W+'full.json'):
    I={}; L=list(A)
    for i in range(0,len(L),20):
        titles={q:(T.get(q,[None])[0] or A[q]['la']) for q in L[i:i+20]}
        base=dict(action='query',format='json',prop='revisions',rvprop='content',rvslots='main',redirects=1,titles='|'.join(titles.values()))
        cont={};P={};m={}
        while True:
            j=get('https://en.wikipedia.org/w/api.php',{**base,**cont});r=j['query'];time.sleep(3)
            m.update({x['from']:x['to'] for k in('normalized','redirects') for x in r.get(k,[])})
            for p in r['pages'].values():
                if 'revisions' in p: P[p['title']]=p['revisions'][0]['slots']['main']['*']
            if 'continue' not in j: break
            cont=j['continue']
        for q,t in titles.items():
            while t in m: t=m[t]
            I[q]=P.get(t,'')
        print(i,flush=True)
    json.dump(I,open(W+'full.json','w'),ensure_ascii=False)
print('textes ok')
