import sys,json;sys.path.insert(0,'/tmp/w/build')
from wd import q
A='/tmp/w/src/'
for g,fs in(('spo',('foot','ten','f1','bas')),('villes',('vil',))):
    I={}
    for f in fs:
        for o in json.load(open(f'{A}{f}/deck.json'))['items']: I[o['q']]=o['nom']
    L=list(I);R={}
    for i in range(0,len(L),300):
        n=q('SELECT ?x (SAMPLE(?i) AS ?im) WHERE { VALUES ?x {'+' '.join('wd:'+x for x in L[i:i+300])+'} ?x wdt:P18 ?i } GROUP BY ?x',A+'im.tsv')
        for l in open(A+'im.tsv').read().split('\n')[1:]:
            if l: x,u=l.split('\t');R[x.strip('<>').split('/')[-1]]=u.strip('<>')
    json.dump([dict(q=x,n=I[x],img=R.get(x)) for x in L],open(f'{A}{g}_imgs.json','w'),ensure_ascii=False);print(g,len(L),len(R),[I[x] for x in L if x not in R])
