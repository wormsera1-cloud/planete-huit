# Loads the source files; every category ends up as {iso3: value} plus its year(s).
import json,csv,re,glob,html
S='/tmp/w/src/'
C=[c for c in json.load(open(S+'countries.json')) if c.get('unMember') or c['cca3'] in('VAT','PSE','TWN','UNK','XKX')]
ISO={c['cca3']:c for c in C}
tld={}
for c in C:
    for t in c['tld']: tld.setdefault(t,c['cca3'])
FB={}
def g(d,*p):
    for k in p:
        if not isinstance(d,dict) or k not in d: return None
        d=d[k]
    return d
SHORT={'Korea, North':'PRK','Korea, South':'KOR'}
for f in glob.glob(S+'factbook.json-master/*/*.json'):
    d=json.load(open(f)); t=g(d,'Communications','Internet country code','text') or ''
    m=re.search(r'\.[a-z]{2}\b',html.unescape(re.sub('<[^>]+>','',t)))
    if '/meta/' in f or not m: continue
    code=tld.get(m[0])
    if code: 
        if code in FB: print('dup',code,f,FB[code][0])
        else: FB[code]=(f,d)
print('no factbook:',[c for c in ISO if c not in FB])
MUL={'thousand':1e3,'million':1e6,'billion':1e9,'trillion':1e12}
def num(t):
    if not t: return None
    t=html.unescape(re.sub('<[^>]+>','',t)).strip()
    m=re.search(r'(-?)\s*\$?\s*(-?[\d,]*\.?\d+)\s*(thousand|million|billion|trillion)?',t)
    if not m or re.match(r'(NA|note|less than)\b',t): return None
    y=re.search(r'\((?:\w+ )?(?:\d{4}-)?(\d{2,4})(?: est\.)?\)',t)
    return (-1 if m[1] else 1)*float(m[2].replace(',',''))*MUL.get(m[3],1), int(y[1]) if y and len(y[1])==4 else None
def fb(sec,fld,*sub,latest=False):
    """latest=True: field holds one entry per year, take the newest."""
    o,ys={},[]
    for k,(f,d) in FB.items():
        x=g(d,sec,fld)
        if x is None: continue
        if latest:
            ks=sorted((q for q in x if re.search(r'\d{4}$',q)),reverse=True)
            x=x[ks[0]] if ks else None
        for s in sub: x=x.get(s) if isinstance(x,dict) else None
        r=num(x.get('text')) if isinstance(x,dict) else None
        if r: o[k]=r[0]; ys+= [r[1]] if r[1] else []
    return o,ys
_c={}
def ow(file,col,minyear=2020):
    if file not in _c: _c[file]=[r for r in csv.DictReader(open(S+file)) if r['iso_code'] in ISO or r['iso_code']=='OWID_KOS']
    o,yy={},{}
    for r in _c[file]:
        k='UNK' if r['iso_code']=='OWID_KOS' else r['iso_code']
        if k in ISO and r[col] and int(r['year'])>=minyear and int(r['year'])>=yy.get(k,0): o[k]=float(r[col]); yy[k]=int(r['year'])
    return o,list(yy.values())
