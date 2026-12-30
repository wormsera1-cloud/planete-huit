import json,glob,re,unicodedata,collections
exec(open('/tmp/w/build/dico_geo_get.py').read().split("if __name__")[0])
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
info={}
for f in glob.glob(R+'pinfo_*.json')+glob.glob(R+'cinfo_*.json'):
    for r in L(f[len(R):-5]): info[qid(r['i'])]=r
city={qid(r['t']) for r in L('sub_city')}
settle={qid(r['t']) for r in L('sub_settle')}|city
capq=json.load(open('/tmp/w/build/data/fusgeo/capq.json'))
deck=json.load(open('/tmp/w/src/vil/deck.json'))['items']
ne={}
for f in json.load(open('/tmp/w/src/vil/ne.geojson'))['features']:
    p=f['properties']
    if p.get('WIKIDATAID'): ne[p['WIKIDATAID']]=max(ne.get(p['WIKIDATAID'],0),p['POP_MAX'])
frc={qid(r['i']) for r in L('frcom')}
prefs={qid(r['c']) for r in L('prefs')}
arr={qid(r['c']) for r in L('arrond')}
tour={qid(r['i']) for r in L('tour')}
famous=set()
for f in glob.glob(R+'fam_*.json'):
    famous|={qid(r['i']) for r in L(f[len(R):-5])}
base=set(capq.values())|{x['q'] for x in deck}
BAD=re.compile(r"^(district|arrondissement|xian |comté|comte |municipalité|province|région|préfecture|aire |agglomération|raïon|secteur|métropole|zone |banlieue|canton|département|république|royaume|État |états?-|île|archipel|délégation|sous-préfecture|district|borough|commune urbaine de|grand |sultanat|émirat|principauté|cité du Vatican|territoire|bannière|conseil|quartier)",re.I)
def label(r): return r.get('f') or r.get('w') or r.get('m') or r.get('e')
C={}
for q,r in info.items():
    ts={qid(t) for t in r.get('ts','').split()}
    pop=int(float(r.get('pop',0))); s=int(r['s'])
    why=None
    if q in base: why='base'
    elif q in prefs: why='pref'
    elif q in frc and pop>30000: why='fr'
    elif q in tour: why='tour'
    elif q in ne and ne[q]>=280000 and s>=15: why='ne'
    elif pop>=280000 and ts&city: why='pop'
    elif q in famous and ts&settle and s>=70: why='fam'
    if why: C[q]=dict(q=q,n=label(r),w=r.get('w'),s=s,pop=pop,npop=ne.get(q,0),why=why,cs=r.get('cs','').split(),ts=sorted(ts),co=r.get('coord'),e=r.get('e'))
