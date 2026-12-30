import re
def clean(s):
    s=re.sub(r'<!--.*?-->','',s,flags=re.S); s=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',s,flags=re.S)
    return s
def field(t,name):
    m=re.search(r'\n\s*\|\s*'+name+r'\s*=[ \t]*([^\n]*)',t)
    return m[1].strip() if m else ''
def num(s):
    s=re.sub(r'\{\{(?:formatnum:|nts\|)?','',s)
    m=re.match(r'[^\d\-−]{0,12}?(-?[\d][\d,  ]*(\.\d+)?)',s.replace('−','-'))
    return float(re.sub('[,  ]','',m[1])) if m else None
def infobox(text):
    t=clean(text); o={}
    for k,n in (('pop','population_total'),('area','area_total_km2'),('alt','elevation_m'),('ft','elevation_ft'),('popm','population_metro'),('popu','population_urban'),('dens','population_density_km2')):
        v=num(field(t,n))
        if v is not None: o[k]=v
    if 'alt' not in o and 'ft' in o: o['alt']=round(o['ft']*0.3048)
    return o
