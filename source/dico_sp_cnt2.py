import json,glob,collections
R='/tmp/w/src/fus/v2/raw/sp/'
def L(p):
    o=[]
    for f in glob.glob(R+p): o+=json.load(open(f))
    return o
sel=json.load(open(R+'f_sel2.json'))
att={r['p'] for r in L('f_att_*.json')};p54={r['p'] for r in L('f_p54_*.json')};occ={r['p'] for r in L('f_occ_*.json')}
print(len(sel),len(set(sel)-att),len(set(sel)-p54),len(set(sel)&occ))
FRK='psg om ol mon ase bor nan lil ren nic len tfc mtp str aux soc met'.split()
M=collections.defaultdict(set);S={}
for k in json.load(open(R+'sq_qid.json')):
    for r in L(f'sq_{k}.json'): M[r['p']].add(k);S[r['p']]=(int(r['s']),int(r.get('y',0)))
for k in json.load(open(R+'sq_qid.json')):
    a=[p for p in M if k in M[p]]
    b=[p for p in a if S[p][1]>=1970 or not S[p][1]]
    print(k,len(a),len([p for p in b if p in sel]),len(b),end=' ; ')
print()
lab={}
for r in L('f_att_*.json'):
    if r['k'] in('fr','en','mul'): lab.setdefault(r['p'],r['v'])
for n in ['Serge Aurier','Hatem Ben Arfa','Steed Malbranque','Jérémy Morel','Younès Kaabouni','Ángel Rangel','Mamadou Niang','Jimmy Briand','Alou Diarra','Étienne Capoue','Benjamin Stambouli','Tanguy Ndombele','Moussa Sissoko','Toifilou Maoulida','Pascal Nouma','Tony Vairelles','Daniel Moreira']:
    q=[p for p,v in lab.items() if v==n]
    print(n,[(p,sorted(M[p]),sel.get(p)) for p in q])

sl=collections.Counter()
for p,v in sel.items():
    fr=bool(M.get(p,set())&set(FRK))
    sl[(fr,min(v,100)//2*2)]+=1
print('fr',[(k[1],v) for k,v in sorted(sl.items()) if k[0]][:15]);print('other',[(k[1],v) for k,v in sorted(sl.items()) if not k[0]][:20])
