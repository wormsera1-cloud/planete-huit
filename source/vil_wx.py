import json,re,sys
sys.path.insert(0,'/tmp/w/build')
from vil_get import *
from vil_panel import *
C=json.load(open(D+'pages.json'))
def templates(text):
    """blocs {{...}} equilibres qui sont des Weather box"""
    text=re.sub(r'<!--.*?-->','',text,flags=re.S)
    text=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',text,flags=re.S)
    for m in re.finditer(r'\{\{\s*(?:#invoke:)?[Ww]eather[ _]?[Bb]ox\s*(?=\|)',text):
        d=0; i=m.start()
        for t in re.finditer(r'\{\{|\}\}',text[i:]):
            d+=1 if t[0]=='{{' else -1
            if d==0: yield text[i:i+t.end()]; break
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def num(s):
    if s is None: return None
    s=s.replace('−','-').replace('&minus;','-')
    s=re.sub(r'\{\{[^{}]*\}\}','',s).replace(',','').strip()
    m=re.match(r'-?\d+(\.\d+)?|-?\.\d+',s)
    return float(m[0]) if m else None
def parse(box):
    P={}
    for part in re.split(r'\|(?![^\[\]]*\]\])',box[2:-2]):
        if '=' in part:
            k,v=part.split('=',1); P[re.sub(r'\s+',' ',k.strip().lower())]=v.strip()
    F=lambda c:(c-32)*5/9; IN=lambda x:x*25.4
    def months(name,unit,conv=None):
        for u,f in ((unit,None),)+(((conv[0],conv[1]),) if conv else ()):
            a=[num(P.get(f'{m} {name} {u}'.strip().lower())) for m in MON]
            if all(x is not None for x in a): return [f(x) if f else x for x in a]
    def year(name,unit,conv=None):
        for u,f in ((unit,None),)+(((conv[0],conv[1]),) if conv else ()):
            x=num(P.get(f'year {name} {u}'.strip().lower()))
            if x is not None: return f(x) if f else x
    o={}
    T=('C',('F',F)); R=(('mm',('inch',IN)),)
    mean=months('mean',*T); hi=months('high',*T); lo=months('low',*T)
    y=year('mean',*T)
    DAYS=[31,28.25,31,30,31,30,31,31,30,31,30,31]
    w=lambda a:sum(x*d for x,d in zip(a,DAYS))/365.25
    if y is None and mean: y=w(mean)
    if y is None and hi and lo: y=(w(hi)+w(lo))/2
    if y is not None: o['tmoy']=round(y,1)
    for key,name,fn in (('tmax','record high',max),('tmin','record low',min)):
        a=months(name,*T); x=year(name,*T)
        if a: x=fn(a+([x] if x is not None else []))
        if x is not None: o[key]=round(x,1)
    for name in ('precipitation','rain'):
        u=('mm',('inch',IN))
        x=year(name,*u); a=months(name,*u)
        if a and (x is None or abs(x-sum(a))>0.1*sum(a)+5): x=sum(a)
        if x is not None:
            o['pluie']=round(x); break
    for name,unit in (('precipitation days',''),('precipitation days','mm'),('rainy days',''),('rain days',''),('rain days','mm'),('precipitation days','inch'),('rainy days','mm')):
        x=year(name,unit); a=months(name,unit)
        if x is None and a: x=sum(a)
        if x is not None:
            o['jpluie']=round(x); o['jseuil']=(name+' '+unit).strip()+' | '+P.get('unit precipitation days',''); break
    x=year('sun',''); a=months('sun','')
    if x is None and a: x=sum(a)
    if x is None:
        d=year('d sun','') ; 
        if d: x=d*365.25
    if x is not None and x>500: o['soleil']=round(x)
    o['_loc']=re.sub(r'[\[\]]','',P.get('location',''))
    return o
