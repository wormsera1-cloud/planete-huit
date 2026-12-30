import json,glob,collections
R='/tmp/w/src/fus/v2/raw/sp/'
sel=json.load(open(R+'f_sel2.json'))
P54=collections.defaultdict(set);lab={};mem=collections.defaultdict(dict)
for f in glob.glob(R+'f_p54_*.json'):
    for r in json.load(open(f)): P54[r['p']].add(r['c'])
for f in glob.glob(R+'f_att_*.json'):
    for r in json.load(open(f)):
        if r['k'] in('fr','en','mul'): lab[r['p']]=r['v']
for f in glob.glob(R+'sq*_qid.json'): 
    Q=json.load(open(f))
    for k in Q:
        for r in json.load(open(R+f'sq_{k}.json')): mem[r['p']][k]=r['s']
QQ={}
for f in glob.glob(R+'sq*_qid.json'):
    for k,v in json.load(open(f)).items(): QQ[v]=k
for w in ['Zhegrova','Emegha','Le Douaron','Laborde','Terrier','Mounié','Aouar','Aït-Nouri','Curkovic','Piazza','Alldritt','Thomas Ramos','Niort']:
    for p,v in lab.items():
        if w in v: print(w,p,v,sel.get(p),dict(mem.get(p,{})),len(P54[p]),[QQ.get(c,c) for c in P54[p]])
for f in ['rug_fr_all.json']:
    print([r for r in json.load(open(R+f)) if any(x in (r.get('fr') or r.get('mul') or r.get('en') or '') for x in ('Alldritt','Thomas Ramos'))])
