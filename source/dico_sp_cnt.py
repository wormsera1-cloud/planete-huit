import json,collections,glob
R='/tmp/w/src/fus/v2/raw/sp/'
FRK='psg om ol mon ase bor nan lil ren nic len tfc mtp str aux soc met'.split()
S={};Y={};fr=set();fo=set()
for k in json.load(open(R+'sq_qid.json')):
    for r in json.load(open(R+f'sq_{k}.json')):
        S[r['p']]=int(r['s']);y=int(r.get('y',0));Y[r['p']]=y
        (fr if k in FRK else fo).add(r['p'])
base={r['p']:int(r['s']) for r in json.load(open(R+'f_base.json'))}
frint={r['p'] for r in json.load(open(R+'f_frint.json'))}
def ok(p,a,b,old):
    y=Y[p];s=S[p]
    if y<1955: return s>=old
    return s>=a if p in fr else s>=b
print(len(fr),len(fo),len(fr|fo), sum(v>=30 for v in base.values()), len(frint))
for a,b,old in [(5,12,25),(8,20,28),(10,22,30),(10,25,30),(12,28,30),(7,18,25)]:
    sel={p for p in fr|fo if ok(p,a,b,old)}
    tot=sel|frint|{p for p,v in base.items() if v>=30}
    print(a,b,old,len(sel),len(tot),len(sel&fr))
