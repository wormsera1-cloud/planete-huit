#!/usr/bin/env python3
"""Construit raw/geo/geo.travail.json à partir de la v1 (pays, capitales, départements, régions)
et du brut Wikidata de raw/geo/. `--final` copie dans v2/geo.json."""
import json,re,sys,glob,unicodedata,collections
exec(open('/tmp/w/build/dico_geo_get.py').read().split("if __name__")[0])
V1=json.load(open('/tmp/w/src/fus/geo.json'))
def G(k): return [r for f in sorted(glob.glob(R+k+'_*.json')) for r in L(f[len(R):-5])]
def GD(k): return {qid(r['i']):r for r in G(k)}
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')))
def cap(s): return s[0].upper()+s[1:]
DATA=json.load(open('/tmp/w/build/data/fus_DATA.json')); MC={x['cca2']:x for x in json.load(open('/tmp/w/src/countries.json'))}
CONT={c[0]:c[2] for c in DATA['countries']}; PNAME={c[0]:c[1] for c in DATA['countries']}
for k,v in MC.items():
    if k not in CONT:
        CONT[k]={'Africa':'Afrique','Asia':'Asie','Europe':'Europe','Americas':'Amériques','Oceania':'Océanie'}.get(v['region']); PNAME[k]=v.get('translations',{}).get('fra',{}).get('common',v['name']['common'])
SAM=set(k for k,v in MC.items() if v.get('subregion')=='South America')
def S(s): return set(s.split())
def coordp(s):
    m=re.match(r'Point\(([-\d.E]+) ([-\d.E]+)',s or '')
    return (float(m[1]),float(m[2])) if m else None
def conts(cs,co):
    """continents d'un lieu (large dans le doute) : A=Afrique As Eu AN AS Oc An"""
    out=set(); x,y=co if co else (None,None)
    if x is not None:
        if y<-60: return {'An'}
        if -170<=x<-30 and y<72:
            if y<12.5 and x>-82 or (y<8 and x>-90): out={'AS'}
            elif x>-140 or y>40: out={'AN'}
    base=set()
    for i in cs:
        c=CONT.get(i)
        base.add({'Afrique':'Af','Asie':'As','Europe':'Eu','Océanie':'Oc','Amériques':'AS' if i in SAM else 'AN'}.get(c))
    base.discard(None)
    if x is not None:
        if 'RU' in cs:
            base.discard('Eu'); base.discard('As')
            base|={'Eu'} if x<55 and x>0 else ({'As','Eu'} if 55<=x<=62 else {'As'})
        if 'TR' in cs:
            base|={'As'}
            if x<29.2 and y>40: base={'Eu'}
            if 28.8<=x<=29.2 and 40.8<y<41.3: base={'Eu','As'}
        if 'EG' in cs and x>32.6: base|={'As'}
        if 'KZ' in cs and x<52: base|={'Eu'}
        if set(cs)&S('GE AM AZ CY'): base|={'Eu','As'}
        if set(cs)&S('FR GB NL US DK ES PT NO AU'):
            if out: return out|({'Oc'} if 'US' in cs and x<-150 and y<25 else set())
            if set(cs)&S('US') and x<-150 and y<25: return {'Oc','AN'}
            if 50<x<60 and y<-10 or 40<x<50 and -15<y<-10: return {'Af'}
            if (x>150 or x<-120) and y<25: return {'Oc'}
            if 'ES' in cs and y<30 and x<-10: return {'Af','Eu'}
            if 'US' in cs and x>-30: base.add('AN')
        if cs and cs[0]=='ID' and x>130: base|={'Oc'}
    if not base: base=out
    return base
CN={'Af':'Afrique','As':'Asie','Eu':'Europe','Oc':'Océanie','AN':'Amériques','AS':'Amériques','An':'Antarctique'}

# ---------------- dictionnaire ----------------
D=[]; IX={}
def add(n,p,c,al=()):
    k=(norm(n),c)
    if k in IX:
        i=IX[k]
    else:
        i=IX[k]=len(D); D.append(dict(n=n,p=int(p),c=c,al=[]))
    D[i]['p']=max(D[i]['p'],int(p))
    for a in al:
        if norm(a)!=norm(D[i]['n']) and a not in D[i]['al']: D[i]['al'].append(a)
    return i
OLD=V1['dict']
for x in OLD:
    if x['c'] in ('pays','capitale','departement','region'): add(x['n'],x['p'],x['c'],x.get('al',()))
    # les index v1 de ces classes sont retrouvés par (nom,classe)
def ni(i): o=OLD[i]; return IX[(norm(o['n']),o['c'])]
Q=[]
def q(t,c,d,a,strict=True):
    a=sorted(set(a))
    if len(a)<6:
        print('ÉCARTÉE (',len(a),')',t); return
    assert t not in [z['t'] for z in Q],t
    Q.append(dict(t=t,c=c,d=d,a=a))

# ---- questions reprises de la v1 (pays, capitales, départements, régions) ----
SKIPT=('Un pays dont le drapeau porte une croix','Un pays dont le nom français s\'écrit en plusieurs mots','Un département dont le nom réunit deux noms')
for z in V1['q']:
    if z['c'] in ('pays','capitale','departement','region') and not z['t'].startswith(SKIPT):
        q(z['t'],z['c'],z['d'],[ni(i) for i in z['a']])
def Qt(t): return next(z for z in Q if z['t'].startswith(t))
def pays(n): return IX[(norm(n),'pays')]
Qt("Un pays dont aucun point")['a'].remove(pays('Palestine'))
z=Qt('Un pays dont le plus haut sommet dépasse 6'); z['a']=sorted(set(z['a'])|{pays('Argentine')})
PAYSK={norm(x['n']):i for i,x in enumerate(D) if x['c']=='pays'}
CAPK={norm(x['n']):i for i,x in enumerate(D) if x['c']=='capitale'}
for i,x in enumerate(D):
    if x['n']=='Pays-Bas' and x['c']=='pays': x['p']=345
exec(open('/tmp/w/build/dico_geo_cit2.py').read())
exec(open('/tmp/w/build/dico_geo_nat.py').read())

# ---------------- finitions ----------------
pn={norm(x['n']) for x in D if x['c']=='pays'}
for x in D:
    if x['c']!='pays' and norm(x['n']) in pn: x['p']=min(x['p'],215)
# supprimer les entrées (hors v1 fixes) qui ne répondent à aucune question
used={i for z in Q for i in z['a']}
keep=[i for i,x in enumerate(D) if i in used or x['c'] in ('pays','capitale','departement','region')]
mp={i:k for k,i in enumerate(keep)}
for z in Q: z['a']=sorted((mp[i] for i in z['a']),key=lambda j:-D[keep[j]]['p'])
out=[]
names={(norm(D[i]['n']),D[i]['c']) for i in keep}
for i in keep:
    x=D[i]; e={'n':x['n'],'p':max(1,x['p']),'c':x['c']}
    al=[a for a in x['al'] if (norm(a),x['c']) not in names]
    if al: e['al']=al[:5]
    out.append(e)
J=json.dumps({'dict':out,'q':Q},ensure_ascii=False,separators=(',',':'))
open(R+'geo.travail.json','w').write(J)
print('dict',len(out),dict(collections.Counter(x['c'] for x in out)))
print('q',len(Q),dict(collections.Counter(x['c'] for x in Q)),'taille',len(J.encode()))
print('lettre %',sum('lettre' in z['t'] for z in Q)/len(Q))
if '--final' in sys.argv:
    assert len(J.encode())<=900_000
    open('/tmp/w/src/fus/v2/geo.json','w').write(J); print('ÉCRIT v2/geo.json')
