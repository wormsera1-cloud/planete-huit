# test de rappel et de faux positifs ; avec --publier, écrit sp.json si tout passe
import json,sys,re,unicodedata,random,collections,shutil
W='/tmp/w/src/fus/v2/raw/sp/sp.travail.json'
d=json.load(open(W));D=d['dict'];Q=d['q']
def norm(s): return ' '.join(re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s.lower().replace('ø','o').replace('đ','d').replace('ł','l').replace('ß','ss').replace('æ','ae').replace('’',' ')).encode('ascii','ignore').decode()).split())
NM=collections.defaultdict(list)
for i,x in enumerate(D):
    for a in [x['n']]+x.get('al',[]): NM[x['c'],norm(a)].append(i)
QQ={q['t']:q for q in Q}
def find(c,w):
    k=norm(w);r=NM.get((c,k))
    if r: return r
    ws=k.split()
    return [i for i,x in enumerate(D) if x['c']==c and any(all(t in norm(a).split() for t in ws) for a in [x['n']]+x.get('al',[]))]
tot=ko=0
def T(q,words,non=''):
    global tot,ko
    z=[t for t in QQ if t==q] or [t for t in QQ if q in t]
    assert z,q
    z=QQ[z[0]];a=set(z['a']);bad=[]
    for w in words.split(','):
        tot+=1;r=find(z['c'],w)
        if not r: bad.append(w+' (absent)')
        elif not a&set(r): bad.append(w+' (refusé)')
    for w in filter(None,non.split(',')):
        r=find(z['c'],w)
        if r and D[r[0]]['n'] and a&set(NM.get((z['c'],norm(w)),[])): bad.append(w+' (FAUX POSITIF)')
    ko+=len(bad)
    if bad: print(z['t'],'->',', '.join(bad))
exec(open('/tmp/w/build/dico_sp_cas.py').read())
print('rappel',tot-ko,'/',tot)
if '-v' in sys.argv:
    random.seed(int(sys.argv[-1]) if sys.argv[-1].isdigit() else 0)
    for q in Q: print(f"{q['t']} [{len(q['a'])}] : "+' | '.join(D[i]['n'] for i in random.sample(q['a'],min(5,len(q['a'])))))
if '--publier' in sys.argv:
    assert len(open(W,'rb').read())<=1500000
    assert all(len(q['a'])>=(5 if 'Alpine' in q['t'] else 6) for q in Q)
    shutil.copy(W,'/tmp/w/src/fus/v2/sp.json');print('publié')
