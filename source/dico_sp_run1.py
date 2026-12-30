s=open('/tmp/w/build/dico_sp_build.py').read().split("exec(open('/tmp/w/build/dico_sp_b3.py')")[0]
exec(s)
FRALL=set(FRK)|set('rei bre lor cae hac bas gui ang tro acn'.split())
F_=[x for x in D if x['c']=='footballeur']
frint={r['p'] for r in loadr('f_frint.json')}
for t1,t2,old in [(8,16,30),(9,18,30),(10,18,30),(10,20,25),(8,20,30),(10,22,30),(12,20,30)]:
    def ok(x):
        if x['q'] in frint or x['q'] in oldf or x['p']>=30: return True
        if 0<x['y']<1968: return x['p']>=old
        return x['p']>=(t1 if x['cl']&FRALL else t2)
    k=[x for x in F_ if ok(x)];print(t1,t2,old,len(k),sum(bool(x['cl']&FRALL) for x in k))
