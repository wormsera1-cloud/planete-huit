exec(open('/tmp/w/build/dico_geo_lib.py').read())
riv={}
for r in G('n_river')+G('n_riverfr'): riv[qid(r['i'])]=r
M={}
for r in G('mouth*'):
    q=qid(r['i']); e=M.setdefault(q,{'mo':set(),'t':set(),'fr':r.get('fr')})
    if 'mo' in r: e['mo'].add(qid(r['mo']))
    if 't' in r: e['t'].add(qid(r['t']))
for q,r in riv.items():
    m=M.setdefault(q,{'mo':set(),'t':set(),'fr':r.get('f')})
    m['mo']|={qid(x) for x in r.get('mouth','').split()}
term=collections.Counter()
def ends(q,seen):
    if q in seen: return set()
    seen.add(q); m=M.get(q)
    if not m or not m['mo']: return {q}
    return set().union(*[ends(x,seen) for x in m['mo']])
for q in riv:
    for t in ends(q,set()):
        if t!=q: term[t]+=1
print(len(riv))
print([(M.get(t,{}).get('fr'),t,n) for t,n in term.most_common(90)])
for n in ['Danube','Seine','Nil','Volga','Rhin','Amazone','Tigre','Oural']:
    for r in riv.values():
        if r.get('f')==n: print(n,r.get('cs'),r.get('length'),r.get('mouth','')[-12:],r.get('conts','')[-40:],r['s'])
x=[r for r in riv.values() if not r.get('cs')]; print('sans pays',len(x),[r.get('f') for r in x[:30]])
print('sans fr',sum(1 for r in riv.values() if not r.get('f')),[r.get('e') for r in riv.values() if not r.get('f')][:30])
for k in ['n_lake','n_desert','n_sea','n_mount','n_range','n_isle','n_deland','n_usstate','n_itreg','n_esreg','n_caprov','n_beprov','n_chcant']:
    l=sorted({qid(r['i']):r for r in G(k)}.values(),key=lambda r:-int(r['s']))
    print('##',k,len(l),' | '.join((r.get('f') or r.get('m') or r.get('e') or '?')+' '+r['s'] for r in l[:(200 if k in('n_sea',) else 60)]))
