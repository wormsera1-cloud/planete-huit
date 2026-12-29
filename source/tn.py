import json,re,collections
from unicodedata import normalize
n=lambda t:re.sub('[^a-z ]','',normalize('NFD',t.replace('-',' ')).lower()).strip()
R=[l.strip().split(';') for l in open('/tmp/w/src/tn/atp.txt')];live={int(a):c for a,b,c,_ in R if c};assert [int(r[0]) for r in R]==list(range(1,201)) and all(int(a[3])>=int(b[3]) for a,b in zip(R,R[1:]))
P=collections.defaultdict(set)
for b in json.load(open('/tmp/w/src/tn/wd.json'))['results']['bindings']:
    w=n(b['pLabel']['value']).split()
    if len(w)>1: P[(w[0][0],' '.join(w[1:]))].add((b['pLabel']['value'],b.get('sLabel',{}).get('value') or b.get('cLabel',{}).get('value'),b['b']['value'][:4]))
for r,nm,_,p in R:
    r=int(r)
    if r in live: continue
    i,s=n(nm).split(' ',1);c=set(P.get((i,s),()))
    if not c:
        for (a,q),v in P.items():
            if a==i and (q.endswith(' '+s) or q.startswith(s+' ')): c|=v
    print(r,nm,sorted(c)[:4])
