#!/usr/bin/env python3
"""Paquet VILLES. python3 -I /tmp/w/build/vil.py (telechargements dans /tmp/w/src/vil/, repris s'ils existent)"""
import json,os,re,sys,math,collections,statistics
sys.path.insert(0,'/tmp/w/build')
from vil_get import *
from vil_panel import PANEL
from vil_wx import templates,parse,num as wnum
from vil_ib import infobox,clean
exec(open('/tmp/w/build/vil_wd.py').read())   # base, pop, alt, area
C=json.load(open(D+'pages.json'))
NE=D+'ne.geojson'
if not os.path.exists(NE): open(NE,'w').write(curl('https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_populated_places.geojson'))
PAYS={x['cca2']:x['translations']['fra']['common'] for x in json.load(open('/tmp/w/src/countries.json'))}
PAYS.update(CD='République démocratique du Congo',RE='La Réunion (France)',MQ='Martinique (France)',PF='Polynésie française',NC='Nouvelle-Calédonie (France)',GL='Groenland')

# ---------- climat ----------
def trans(text):
    return ['Template:'+m[1].strip() for m in re.finditer(r'\{\{\s*([^{}|\n#<]*?(?:[Ww]eather[ _]?box|[Ww]eatherbox)[^{}|\n/<]*?)\s*(?=[\|}])',text)
            if m[1].lower().replace(' ','')!='weatherbox']
T=pages(sorted({t for c in PANEL for t in trans(C[c['en']]['text'])}),'tpl.json')
def boxes(text):
    r=[parse(b) for b in templates(text)]
    for t in trans(text): r+=[parse(b) for b in templates(T.get(t,{}).get('text',''))]
    return r
WX={c['en']:boxes(C[c['en']]['text']) for c in PANEL}
need=[c['en'] for c in PANEL if any(all(k not in b for b in WX[c['en']]) for k in ('tmoy','tmax','tmin','pluie','soleil'))]
CL=pages(['Climate of '+e for e in need],'clim.json')
T.update(pages(sorted({t for v in CL.values() for t in trans(v.get('text',''))}),'tpl.json'))
for e in need: WX[e]+=boxes(CL['Climate of '+e].get('text',''))
def climat(e):
    o={}
    for b in WX[e]:          # la 1re boite de l'article fait foi, les suivantes comblent
        if 'jpluie' in b and not re.search(r'\b1(\.0)?\s*mm|0\.04\s*in',b.get('jseuil','')): b={k:v for k,v in b.items() if k!='jpluie'}
        for k,v in b.items():
            if k[0]!='_' and k!='jseuil': o.setdefault(k,v)
    return o

# ---------- tableaux wikitext ----------
def table(t):
    """lignes d'une wikitable, rowspan/colspan deroules"""
    rows=[]; span={}
    for raw in re.split(r'\n\|-[^\n]*',clean(t)):
        cells=[]
        for l in raw.split('\n'):
            if l.startswith('|') and not l.startswith(('|}','|+')): cells+=re.split(r'\|\|',l[1:])
            elif l.startswith('!') or l.startswith('{|'): continue
            elif cells: cells[-1]+=' '+l
        if not cells: continue
        row=[]; col=0; it=iter(cells)
        while True:
            if col in span:
                v,n=span[col]; row.append(v); span[col]=(v,n-1)
                if n==1: del span[col]
                col+=1; continue
            x=next(it,None)
            if x is None: break
            m=re.match(r'((?:\s*[\w-]+\s*=\s*(?:"[^"]*"|[^\s|\[{]+))+)\s*\|(?!\|)(.*)',x,re.S)
            attr,val=(m[1],m[2]) if m else ('',x)
            rs=re.search(r'rowspan\s*=\s*"?(\d+)',attr); cs=re.search(r'colspan\s*=\s*"?(\d+)',attr)
            for _ in range(int(cs[1]) if cs else 1):
                row.append(val.strip())
                if rs and int(rs[1])>1: span[col]=(val.strip(),int(rs[1])-1)
                col+=1
        rows.append(row)
    return rows
def links(s): return [m[1].split('#')[0].strip() for m in re.finditer(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',s)]
def cell_num(s,km=False):
    s=re.sub(r'\{\{nts\|([\d.,]+)\}\}',r'\1',s)
    m=re.search(r'\{\{(?:cvt|convert)\|\s*([\d.,]+)\s*\|\s*mi\b',s)
    if km and m: return round(wnum(m[1])*1.609344,1)
    s=re.sub(r'\{\{(?:cvt|convert)\|',' ',s)
    s=re.sub(r'\[\[[^\]|]*\|','',s).replace(']]','').replace('[[','')
    s=re.sub(r'\{\{[^{}]*\}\}','',s) if not re.match(r'\s*[\d]',s) else s
    return wnum(s.strip().strip("'"))
LS=pages(['List of metro systems','List of cities by sunshine duration'],'lists.json')
ALIAS={'New York City':{'New York City','New York'},'Washington, D.C.':{'Washington, D.C.'},'Kyiv':{'Kyiv','Kiev'},'Delhi':{'Delhi','New Delhi'},
 'Brussels':{'Brussels','City of Brussels'},'Tel Aviv':{'Tel Aviv'},'Saint Petersburg':{'Saint Petersburg'},'Bangalore':{'Bangalore','Bengaluru'}}
def names(e): return ALIAS.get(e,{e,e.split(',')[0]})
# metro : on somme les reseaux d'une meme ville
mt=LS['List of metro systems']['text']; i=mt.find('! Name'); mt=mt[i:mt.find('\n|}',i)]
MET=collections.defaultdict(lambda:[0,0,0]); CITIES=[]
for r in table(mt):
    if len(r)<7: continue
    city=set(links(r[1])) or {r[1].strip()}
    st=cell_num(r[5]); km=cell_num(r[6],True); CITIES.append((city,r[0],st,km))
def metro(e):
    s=k=0; hit=False
    for city,name,st,km in CITIES:
        if city&names(e):
            hit=True
            if st is None or km is None: print('metro illisible',e,name,st,km)
            s+=st or 0; k+=km or 0
    return (round(s),round(k,1)) if hit else (0,0)
# ensoleillement (liste) en secours
SUN={}
for r in table(LS['List of cities by sunshine duration']['text']):
    if len(r)>=15:
        v=wnum(re.sub(r'^.*\}\}[;"\s]*\|','',r[14]).strip())
        l=links(r[1])
        if v and v>500 and l: SUN.setdefault(l[0],v)

# ---------- Wikidata + Natural Earth ----------
g=collections.defaultdict(lambda:collections.defaultdict(list))
for n,l in (('base',base),('pop',pop),('alt',alt),('area',area)):
    for x in l: g[x['c'].split('/')[-1]][n].append(x)
ne=[f['properties'] for f in json.load(open(NE))['features']]
def dist(lo1,la1,lo2,la2):
    a,b,c,d=map(math.radians,(lo1,la1,lo2,la2))
    return 2*6371*math.asin(math.sqrt(math.sin((d-b)/2)**2+math.cos(b)*math.cos(d)*math.sin((c-a)/2)**2))
def agglo(qid,p,noms):
    for f in ne:
        if f.get('WIKIDATAID')==qid: return f['POP_MAX']
    m=[f for f in ne if dist(p[0],p[1],f['LONGITUDE'],f['LATITUDE'])<30 and (f['NAME'] in noms or f['NAMEASCII'] in noms)]
    return max(m,key=lambda f:f['POP_MAX'])['POP_MAX'] if m else None

# corrections : (valeur, ou None = on retire) quand la source structuree ne parle pas de la ville elle-meme
POP_WD={'Johannesburg','Algiers','Zanzibar City'}           # l'infobox vise un autre perimetre
POP_NO={'Zanzibar City'}
ALT_WD={'Naples','Lima','Casablanca','Grenoble','Delhi','Pyongyang'}
AREA_IB={'Panama City','Delhi'}
AREA_NO={'Dubai','Sydney','Melbourne'}   # WD = aire metropolitaine ou erreur
items=[]; PZ=PANEL
PARIS=None
for c in PZ:
    e=c['en']; qid=C[e]['qid']; d=g[qid]; ib=infobox(C[e]['text']); v={}
    m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',d['base'][0]['coord']); p=[round(float(m[1]),4),round(float(m[2]),4)]
    if e=='Paris': PARIS=p
    wp=sorted((x for x in d['pop'] if 'Deprecated' not in x['rank']),key=lambda x:('Preferred' in x['rank'],x.get('d','')))
    wp=float(wp[-1]['v']) if wp else None
    hab=wp if e in POP_WD else (ib.get('pop') if ib.get('pop',0)>5000 else wp)
    if hab and e not in POP_NO: v['pop']=round(hab)
    a=agglo(qid,p,names(e)|{c['nom']})
    if a and a<v.get('pop',0):     # Natural Earth perime : infobox si elle depasse la ville, sinon on retire
        a=next((ib[k] for k in ('popu','popm') if ib.get(k,0)>=v['pop']),None)
    if a: v['agglo']=round(a)
    wa=sorted(float(x['v']) for x in d['alt'])
    h=None
    if ib.get('alt') is not None and e not in ALT_WD: h=ib['alt']
    elif wa: h=statistics.median_low(wa)
    if h is not None: v['alt']=round(h)
    s=[float(x['v'])/1e6 for x in d['area'] if not x.get('part')]
    s=ib.get('area') if e in AREA_IB else (s[0] if s else ib.get('area'))
    if s and e not in AREA_NO:
        v['surface']=round(s,1)
        if 'pop' in v: v['densite']=round(v['pop']/s)
    v['nord']=round(p[1],2); v['equat']=round(abs(p[1]),2)
    w=climat(e)
    if 'tmoy' in w: v['chaud']=v['froid']=w['tmoy']
    if 'tmax' in w: v['rchaud']=w['tmax']
    if 'tmin' in w: v['rfroid']=w['tmin']
    for k in ('pluie','soleil'):
        if k in w: v[k]=w[k]
    if 'soleil' not in v:
        for n in names(e):
            if n in SUN: v['soleil']=round(SUN[n]); break
    v['metro'],v['metrokm']=metro(e)
    v['celeb']=int(d['base'][0]['sl'])
    items.append(dict(q=qid,nom=c['nom'],z=c['z'],k=c['k'],info=PAYS[c['z']],p=p,v=v))
for it in items: it['v']['paris']=round(dist(*PARIS,*it['p']))

# ---------- categories ----------
W='https://en.wikipedia.org/wiki/'; Y='décembre 2026'
def cat(i,e,n,t,gr,u,x,s,src,asc=0,f='',z=0,y=Y,note=''):
    return dict(id=i,e=e,n=n,t=t,g=gr,u=u,x=x,s=s,y=y,src=src,asc=asc,f=f,z=z,note=note)
WP='Wikipédia'; WD='Wikidata'; WPU=W+'Main_Page'
cats=[
cat('pop','👥','Population de la ville','Habitants de la ville seule','Démographie','habitants','Le nombre d’habitants de la ville elle-même, sans sa banlieue. Les limites varient d’un pays à l’autre : Chongqing, en Chine, arrive en tête car sa commune est grande comme un pays.',WP+' / '+WD,WPU,f='pop'),
cat('agglo','🏙️','Population de l’agglo','La ville et sa banlieue','Démographie','habitants','Le nombre d’habitants de la ville avec toute sa banlieue. Ce sont des estimations qui dépendent de la façon de tracer la banlieue ; Jakarta et Tokyo sont tout en haut.','Natural Earth / Wikipédia','https://github.com/nvkelso/natural-earth-vector',f='pop',y='années 2010'),
cat('densite','🐜','Densité de population','Habitants au km² dans la ville','Démographie','hab./km²','Le nombre d’habitants de la ville divisé par sa surface : plus c’est élevé, plus on est serrés. La banlieue ne compte pas.',WP+' / '+WD,WPU,f='surface'),
cat('surface','📐','Superficie','Surface de la ville','Géographie','km²','La surface du territoire de la ville, sans la banlieue. Certaines villes chinoises englobent d’immenses campagnes.',WD,'https://www.wikidata.org',f='surface'),
cat('alt','⛰️','La plus haute','Altitude de la ville','Géographie','m','La hauteur de la ville au-dessus du niveau de la mer. Lhassa, au Tibet, et La Paz, en Bolivie, sont tout en haut.',WP+' / '+WD,WPU),
cat('nord','🧭','La plus au nord','Latitude','Géographie','° de latitude','Plus la ville est proche du pôle Nord, mieux elle est classée. Les villes de l’hémisphère sud ont une valeur négative.',WD,'https://www.wikidata.org',f='lat'),
cat('equat','🌍','Près de l’équateur','Distance à l’équateur en degrés','Géographie','° de l’équateur','La ville la plus proche de l’équateur est première, qu’elle soit au nord ou au sud.',WD,'https://www.wikidata.org',asc=1,f='lat'),
cat('paris','🗼','La plus loin de Paris','Distance à vol d’oiseau','Géographie','km','La distance en ligne droite depuis Paris, calculée avec les coordonnées. Le trajet réel en avion ou en voiture peut être plus long.',WD+' (calcul)','https://www.wikidata.org'),
cat('chaud','☀️','La plus chaude','Température moyenne sur l’année','Climat','°C','La température moyenne sur toute l’année, jour et nuit, été comme hiver. Ce n’est pas le record d’un jour.',WP,WPU,f='temp'),
cat('froid','❄️','La plus froide','Température moyenne sur l’année','Climat','°C','La ville dont la température moyenne sur toute l’année est la plus basse est première. Iakoutsk, en Sibérie, est imbattable.',WP,WPU,asc=1,f='temp'),
cat('rchaud','🥵','Record de chaleur','La température la plus haute relevée','Climat','°C','La plus forte chaleur jamais mesurée à la station météo de la ville, un seul jour suffit.',WP,WPU,f='rec'),
cat('rfroid','🥶','Record de froid','La température la plus basse relevée','Climat','°C','Le froid le plus intense jamais mesuré à la station météo de la ville : plus c’est bas, mieux c’est classé.',WP,WPU,asc=1,f='rec'),
cat('pluie','🌧️','La plus arrosée','Pluie (et neige) par an','Climat','mm','La hauteur d’eau qui tombe en moyenne en un an, neige fondue comprise. Cela mesure la quantité, pas le nombre de jours.',WP,WPU,f='pluie'),
cat('soleil','🌞','La plus ensoleillée','Heures de soleil par an','Climat','heures','Le nombre moyen d’heures où le soleil brille sur une année.',WP,W+'List_of_cities_by_sunshine_duration'),
cat('metro','🚇','Stations de métro','Nombre de stations','Transports','stations','Le nombre de stations de métro de la ville, tous réseaux de métro réunis. Trams et trains de banlieue ne comptent pas ; sans métro, on n’est pas classé.',WP,W+'List_of_metro_systems',f='metro',z=1),
cat('metrokm','🛤️','Longueur du métro','Kilomètres de lignes','Transports','km','La longueur totale du réseau de métro. Trams et trains de banlieue ne comptent pas ; sans métro, on n’est pas classé.',WP,W+'List_of_metro_systems',f='metro',z=1),
cat('celeb','⭐','La plus célèbre','Nombre de pages Wikipédia','Culture','langues','Le nombre de Wikipédias en différentes langues (et projets cousins) qui parlent de la ville. C’est une mesure de sa renommée dans le monde.',WD,'https://www.wikidata.org'),
]
pre=[{'id':'vil1','n':'Classique','e':'🎯','k':'pop alt chaud soleil metro paris nord celeb'},
 {'id':'vil2','n':'Météo','e':'🌦️','k':'chaud froid rchaud rfroid pluie soleil nord equat'},
 {'id':'vil3','n':'Vie urbaine','e':'🏙️','k':'pop agglo densite surface metro metrokm celeb alt'},
 {'id':'vil4','n':'Globe-trotter','e':'🧳','k':'paris equat alt soleil pluie froid agglo celeb'}]
json.dump(dict(items=items,cats=cats,pre=pre),open(D+'deck.json','w'),ensure_ascii=False,separators=(',',':'))

# recoupement avec une seconde source (liste d'ensoleillement, altitudes Wikidata)
ok=ko=0
for c,it in zip(PANEL,items):
    l=next((SUN[n] for n in names(c['en']) if n in SUN),None)
    if l and 'soleil' in it['v']:
        if abs(l-it['v']['soleil'])<=0.08*l: ok+=1
        else: ko+=1; print('ecart soleil',it['nom'],it['v']['soleil'],'liste',round(l))
    wa=sorted(float(x['v']) for x in g[it['q']]['alt'])
    if wa and 'alt' in it['v'] and min(abs(it['v']['alt']-x) for x in wa)>60: print('ecart altitude',it['nom'],it['v']['alt'],wa)
print('soleil recoupe : ok',ok,'ecarts',ko)
assert len({i['q'] for i in items})==len(items)
N=len(items); print('\nVILLES',N,'dont connues',sum(i['k'] for i in items))
for c in cats:
    l=[(i['v'][c['id']],i['nom']) for i in items if c['id'] in i['v'] and not(c['z'] and not i['v'][c['id']])]
    l.sort(key=lambda t:t[0],reverse=not c['asc'])
    have=sum(c['id'] in i['v'] for i in items)
    print(f"\n{c['id']} {have}/{N} ({100*have//N}%) classes {len(l)}\n  top:",'; '.join(f'{n} {v}' for v,n in l[:7]),'\n  fin:','; '.join(f'{n} {v}' for v,n in l[-3:]))
