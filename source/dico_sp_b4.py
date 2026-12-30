# ================= homonymes, contrôles et écriture (sous un nom de travail ; dico_sp_test.py publie sp.json)
def tag(x,k):
    if k==0: return x.get('y') or PFR.get(x.get('z') if isinstance(x.get('z'),str) else '')
    if k==1:
        z=x.get('z') if isinstance(x.get('z'),str) else (sorted(x.get('zs') or x.get('z') or [''])[0])
        return PFR.get(z,z)
    return x.get('q','')[-4:]
for k in (0,1,2):
    grp=collections.defaultdict(list)
    for x in D: grp[x['c'],norm(x['n'])].append(x)
    for (c,_),l in grp.items():
        if len(l)<2: continue
        l.sort(key=lambda x:-x['p'])
        for x in (l[1:] if k==0 else l[1:]):
            t=tag(x,k)
            if t: x['al']=[x['n']]+[a for a in x['al'] if a!=x['n']];x['n']=f"{x['n']} ({t})"
grp=collections.Counter((x['c'],norm(x['n'])) for x in D)
dup=[k for k,v in grp.items() if v>1];print('doublons restants',dup)
for x in D:
    seen={norm(x['n'])};al=[]
    for a in x['al']:
        a=' '.join(a.split())
        if a and norm(a) and norm(a) not in seen and not(x['c'] in('club de foot','footballeur','rugbyman','stade') and set(norm(x['n']).split())<=set(norm(a).split())): seen.add(norm(a));al.append(a)
    x['al']=al
ix={id(x):i for i,x in enumerate(D)}
assert len({q['t'] for q in Q})==len(Q)
out=[]
for q in Q:
    a=list(dict.fromkeys(ix[id(x)] for x in q['a']))
    assert all(D[i]['c']==q['c'] for i in a) and len(a)>=(5 if 'Alpine' in q['t'] else 6),q['t']
    a.sort(key=lambda i:-D[i]['p'])
    out.append(dict(t=q['t'],c=q['c'],d=q['d'],a=a))
J=json.dumps({'dict':[dict(n=x['n'],p=x['p'],c=x['c'],**({'al':x['al']} if x['al'] else {})) for x in D],'q':out},ensure_ascii=False,separators=(',',':'))
open(RAW+'sp.travail.json','w').write(J)
print('dictionnaire',len(D),dict(collections.Counter(x['c'] for x in D)))
print('questions',len(Q),dict(collections.Counter(q['c'] for q in Q)))
print('octets',len(J.encode()),'lettre',sum('lettre' in q['t'] or 'commence' in q['t'] for q in Q))
