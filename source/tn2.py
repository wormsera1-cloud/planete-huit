import json,re,collections,sys,io,contextlib
sys.path.insert(0,'/tmp/w/build')
with contextlib.redirect_stdout(io.StringIO()): import tn; from base import ISO
H={'BU':'CHN'}
hand={94:'CHN',107:'CHN',108:'BOL',127:'SRB',140:'KOR',144:'HRV',154:'FRA',156:'DEU',160:'CHN',167:'ITA',171:'NOR',181:'DEU',182:'DNK',190:'AUS',191:'CAN',197:'USA'}
nm={c['name']['common']:k for k,c in ISO.items()};nm.update({'Czech Republic':'CZE','Kingdom of Denmark':'DNK'})
T=[]
for r,name,c,p in tn.R:
    r=int(r)
    if not c:
        if r in hand:c=hand[r]
        else:
            i,s=tn.n(name).split(' ',1);v=set(tn.P.get((i,s),()))
            if not v:
                for (a,q),w in tn.P.items():
                    if a==i and (q.endswith(' '+s) or q.startswith(s+' ')): v|=w
            cs={nm[x[1]] for x in v if x[1]};assert len(cs)==1,(name,v);c=cs.pop()
    T.append((r,name,c,int(p)))
json.dump(T,open('/tmp/w/src/tn/final.json','w'),ensure_ascii=False)
def rank(f,N=200):
    d=collections.Counter()
    for r,_,c,p in T:
        if r<=N and c!='HKG': d[c]+=f(r,p)
    return d.most_common()
if __name__=='__main__':
    F={'nb top100':(lambda r,p:1,100),'nb top200':(lambda r,p:1,200),'points top200':(lambda r,p:p,200),'points top100':(lambda r,p:p,100),'pts^1.25':(lambda r,p:(p/100)**1.25,200),'pts^1.5':(lambda r,p:(p/100)**1.5,200),'100/sqrt(rang)':(lambda r,p:100/r**.5,200),'100/rang':(lambda r,p:100/r,200)}
    for k,(f,N) in F.items():
        l=rank(f,N);print(f'{k:16}',' '.join(f'{i+1}.{c} {v:.0f}' for i,(c,v) in enumerate(l[:12])),len(l))
    for c in('FRA','ESP'):print(c,[(r,n,p) for r,n,k,p in T if k==c])
