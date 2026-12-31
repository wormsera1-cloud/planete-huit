import sys,os,base64,json,datetime,collections;sys.path.insert(0,'/tmp/w/build')
from base import *
G,P,E,V,N,X,T,M='Geography','People and Society','Economy','Environment','Energy','Communications','Transportation','Military and Security'
W='World Factbook (CIA), dernière édition publiée'
CATS=[]
def yr(ys):
    c=collections.Counter(ys)
    if not c: return 'dernière valeur connue'
    a,b=min(c),max(c); top=c.most_common(1)[0][0]
    return str(top) if a==b else f'{top} pour la plupart des pays'
def add(id,e,n,t,g,u,data,s,f=None,z=0,asc=0,scale=1,y=None,note=None,min_=0):
    o,ys=data
    o={k:v*scale for k,v in o.items() if k in ISO and v is not None}
    CATS.append(dict(id=id,e=e,n=n,t=t,g=g,u=u,o=o,s=s,f=f,z=z,asc=asc,y=y or yr(ys),note=note))
def fix(d,**k): d[0].update(k); return d
def drop(d,*k):
    for q in k: d[0].pop(q,None)
    return d
geo,pop,eco,en,tr,env='Géographie','Population','Économie','Énergie','Transports et tech','Environnement'
# --- géographie
area=fb(G,'Area','total ');area[0].update(VAT=.44,PSE=6020)
def peak():
    o={}
    for k,(f,d) in FB.items():
        t=re.sub('<[^>]+>',' ',html.unescape(g(d,G,'Elevation','highest point','text') or ''))
        t=re.split(r';|note',t)[0]; m=re.findall(r'\d[\d,]*\.?\d*',re.sub(r'\bK2\b|\(.*?\)','',t))
        if m:o[k]=float(m[-1].replace(',',''))
    return o,[]
add('superficie','🗺️','Superficie','Surface totale du pays',geo,'km²',area,W,'aire')
add('petit','🏝️','Plus petit pays','Surface totale, du plus petit au plus grand',geo,'km²',area,W,'aire',asc=1)
add('sommet','🏔️','Plus haut sommet','Altitude du point culminant',geo,'m',peak(),W,'alt')
add('altitude','⛰️','Altitude moyenne','Altitude moyenne du territoire',geo,'m',fb(G,'Elevation','mean elevation'),W,'alt')
add('cotes','🏖️','Longueur des côtes','Longueur du littoral',geo,'km',fb(G,'Coastline'),W,z=1)
add('frontieres','🚧','Longueur des frontières','Longueur totale des frontières terrestres',geo,'km',fb(G,'Land boundaries','total'),W,'front',z=1)
add('foret','🌲','Part de forêt','Part du territoire couverte de forêt',geo,'%',fb(G,'Land use','forest'),W)
add('cultures','🌱','Terres cultivables','Part du territoire en terres arables',geo,'%',fb(G,'Land use','agricultural land: arable land'),W)
nb=({k:len([b for b in c['borders'] if b in ISO or b=='KOS' or b=='UNK']) for k,c in ISO.items()},[])
add('voisins','🤝','Nombre de voisins','Pays partageant une frontière terrestre',geo,'pays',nb,'mledoze/countries','front',z=1)
cap=({k:abs(c['latlng'][0]) for k,c in ISO.items()},[])
add('nord','🧭','Loin de l’équateur','Latitude du centre du pays, au nord ou au sud',geo,'°',cap,'mledoze/countries','lat')
add('equateur','🌞','Près de l’équateur','Latitude du centre du pays, la plus proche de 0°',geo,'°',cap,'mledoze/countries','lat',asc=1)
# --- population
pp=fb(P,'Population','total');pp[0]['PSE']=5.5e6
add('population','👥','Population','Nombre d’habitants',pop,'habitants',pp,W,'pop')
add('densite','🧍','Densité','Habitants par km²',pop,'hab./km²',({k:pp[0][k]/area[0][k] for k in pp[0] if area[0].get(k)},pp[1]),W,'dens')
add('vide','🏜️','Pays le plus vide','Habitants par km², du moins dense au plus dense',pop,'hab./km²',({k:pp[0][k]/max(area[0].get(k,0),.44) for k in pp[0]},pp[1]),W,'dens',asc=1)
add('age','👵','Population la plus âgée','Âge médian',pop,'ans',fb(P,'Median age','total'),W,'age')
add('jeune','🧒','Population la plus jeune','Âge médian, du plus bas au plus haut',pop,'ans',fb(P,'Median age','total'),W,'age',asc=1)
add('fecondite','👶','Enfants par femme','Indice de fécondité',pop,'enfants',fb(P,'Total fertility rate'),W,'nat')
add('croissance_pop','📈','Croissance de la population','Hausse annuelle du nombre d’habitants',pop,'%',fb(P,'Population growth rate'),W,'nat')
add('esperance','❤️','Espérance de vie','Espérance de vie à la naissance',pop,'ans',fb(P,'Life expectancy at birth','total population'),W)
add('urbain','🏙️','Population urbaine','Part des habitants vivant en ville',pop,'%',fb(P,'Urbanization','urban population'),W)
add('medecins','🩺','Médecins','Médecins pour 1 000 habitants',pop,'pour 1 000',fb(P,'Physician density'),W)
add('obesite','🍔','Obésité','Part des adultes obèses',pop,'%',fb(P,'Obesity - adult prevalence rate'),W)
add('alcool','🍺','Consommation d’alcool','Litres d’alcool pur par adulte et par an',pop,'litres',fb(P,'Alcohol consumption per capita','total'),W,'alc')
add('biere','🍻','Buveurs de bière','Alcool pur bu sous forme de bière, par adulte',pop,'litres',fb(P,'Alcohol consumption per capita','beer'),W,'alc')
add('vinbu','🥂','Buveurs de vin','Alcool pur bu sous forme de vin, par adulte',pop,'litres',fb(P,'Alcohol consumption per capita','wine'),W,'alc')
add('tabac','🚬','Tabagisme','Part des adultes qui consomment du tabac',pop,'%',fb(P,'Tobacco use','total'),W)
add('refugies','🫂','Réfugiés accueillis','Nombre de réfugiés présents',pop,'personnes',fb('Transnational Issues','Refugees and internally displaced persons','refugees'),W,z=1)
add('education','🎓','Dépenses d’éducation','Part du PIB consacrée à l’éducation',pop,'% du PIB',fb(P,'Education expenditure','Education expenditure (% GDP)'),W)
# --- économie
add('pib','💰','PIB','Produit intérieur brut au taux de change',eco,'$',fb(E,'GDP (official exchange rate)'),W,'pib')
add('pibhab','💶','PIB par habitant','PIB par habitant, en parité de pouvoir d’achat',eco,'$',fb(E,'Real GDP per capita',latest=True),W,'pibhab')
add('inflation','🎈','Inflation','Hausse annuelle des prix',eco,'%',fb(E,'Inflation rate (consumer prices)',latest=True),W)
add('chomage','📉','Chômage','Part des actifs sans emploi',eco,'%',fb(E,'Unemployment rate',latest=True),W)
add('exportations','🚢','Exportations','Valeur des biens et services exportés',eco,'$',fb(E,'Exports',latest=True),W,'com')
add('importations','📦','Importations','Valeur des biens et services importés',eco,'$',fb(E,'Imports',latest=True),W,'com')
add('reserves','🏦','Réserves d’or et devises','Réserves de change et d’or',eco,'$',fb(E,'Reserves of foreign exchange and gold',latest=True),W)
add('inegalites','⚖️','Inégalités de revenus','Indice de Gini, du plus inégal au moins inégal',eco,'/100',fb(E,'Gini Index coefficient - distribution of family income',latest=True),W)
add('transferts','💌','Argent de la diaspora','Transferts reçus de l’étranger, en part du PIB',eco,'% du PIB',fb(E,'Remittances',latest=True),W)
add('armee','🪖','Effort militaire','Dépenses militaires en part du PIB',eco,'% du PIB',fb(M,'Military expenditures',latest=True),W,'mil')
# --- énergie
O='Our World in Data (Energy Institute, Ember)';o2='Our World in Data (Global Carbon Budget)'
en_='owid-energy-data.csv';co_='owid-co2-data.csv'
def prod(kind): return fb(N,*kind)
add('petrole','🛢️','Production de pétrole','Pétrole produit par jour',en,'barils/jour',prod(('Petroleum','total petroleum production')),W,'pet',z=1)
add('respetrole','⛽','Réserves de pétrole','Réserves prouvées de brut',en,'barils',prod(('Petroleum','crude oil estimated reserves')),W,'pet',z=1)
add('gaz','🔥','Gaz naturel','Production annuelle de gaz naturel',en,'m³',prod(('Natural gas','production')),W,z=1)
add('charbon','⛏️','Charbon','Production annuelle de charbon',en,'tonnes',prod(('Coal','production')),W,z=1)
for i,e,n,c in[('solaire','☀️','Énergie solaire','solar'),('eolien','🌬️','Énergie éolienne','wind'),('hydro','💧','Énergie hydraulique','hydro'),('nucleaire','⚛️','Énergie nucléaire','nuclear')]:
    add(i,e,n,'Électricité produite en un an',en,'TWh',ow(en_,c+'_electricity'),O,z=1)
add('elec_hab','💡','Électricité par habitant','Production d’électricité par habitant',en,'kWh',ow(en_,'per_capita_electricity'),O)
add('renouv','♻️','Électricité renouvelable','Part des renouvelables dans l’électricité',en,'%',ow(en_,'renewables_share_elec'),O)
# --- environnement
add('co2','🏭','Émissions de CO₂','CO₂ émis par an, énergie et ciment',env,'tonnes',ow(co_,'co2'),o2,'co2',scale=1e6)
add('co2hab','💨','CO₂ par habitant','CO₂ émis par personne et par an',env,'tonnes',ow(co_,'co2_per_capita'),o2,'co2')
add('air','😷','Pollution de l’air','Particules fines, moyenne annuelle',env,'µg/m³',fb(V,'Particulate matter emissions'),W)
add('eau','🚰','Eau douce disponible','Ressources renouvelables en eau',env,'m³ par an',drop(fb(V,'Total renewable water resources'),'TWN'),W)
add('unesco','🏛️','Sites UNESCO','Sites inscrits au patrimoine mondial',geo,'sites',fb('Government','National heritage','total World Heritage Sites'),W,z=1)
# --- transports et tech
add('aeroports','🛫','Aéroports','Nombre d’aéroports et aérodromes',tr,'aéroports',fb(T,'Airports'),W)
add('heliports','🚁','Héliports','Nombre d’héliports',tr,'héliports',fb(T,'Heliports'),W,z=1)
add('rail','🚆','Chemins de fer','Longueur du réseau ferré',tr,'km',fb(T,'Railways','total'),W,z=1)
add('navires','⚓','Marine marchande','Navires battant pavillon du pays',tr,'navires',fb(T,'Merchant marine','total'),W,z=1)
add('ports','🛳️','Ports','Nombre de ports maritimes',tr,'ports',fb(T,'Ports','total ports'),W,z=1)
add('internet','🌐','Accès à Internet','Part des habitants connectés',tr,'%',fb(X,'Internet users','percent of population'),W)
add('mobiles','📱','Abonnements mobiles','Nombre d’abonnements mobiles',tr,'abonnements',fb(X,'Telephones - mobile cellular','total subscriptions'),W)
if os.path.exists('/tmp/w/build/more.py'): exec(open('/tmp/w/build/more.py').read())

NAME={'PLW':'Palaos','NGA':'Nigeria','SAU':'Arabie saoudite','MUS':'Maurice','COD':'RD Congo','COG':'Congo','CAF':'Centrafrique','ARE':'Émirats arabes unis','GBR':'Royaume-Uni','USA':'États-Unis','BIH':'Bosnie-Herzégovine','VCT':'Saint-Vincent','KNA':'Saint-Christophe','STP':'Sao Tomé-et-Principe','ATG':'Antigua-et-Barbuda','TTO':'Trinité-et-Tobago','PNG':'Papouasie-N.-Guinée','FSM':'Micronésie','MMR':'Birmanie','VAT':'Vatican','PSE':'Palestine','CPV':'Cap-Vert','MHL':'Îles Marshall','SLB':'Îles Salomon'}
REG={'Europe':'Europe','Africa':'Afrique','Asia':'Asie','Americas':'Amériques','Oceania':'Océanie'}
keys=sorted(ISO,key=lambda k:-pp[0].get(k,0))
geo_=json.load(open('/tmp/w/geo/geo.json')); cap_=collections.defaultdict(list)
for x in json.load(open('/tmp/w/geo/cap.json'))['results']['bindings']: cap_[x['iso']['value']].append(x['capLabel']['value'])
CAP={'BO':'Sucre','LK':'Sri Jayawardenapura Kotte','SZ':'Mbabane','YE':'Sanaa','ZA':'Pretoria','AG':'Saint John’s','TO':'Nuku’alofa','PS':'Ramallah (siège du gouvernement)','IL':'Jérusalem (statut contesté)','DE':'Berlin','CY':'Nicosie'}
from unicodedata import normalize
pl=lambda t:re.sub('[^a-z]','',normalize('NFD',t).lower())
def info(k):
    c=ISO[k]; a2=c['cca2']; x=geo_['c'][k]; i=geo_['info'][k]; cap=CAP.get(a2) or cap_[a2][0]; nm=NAME.get(k,c['translations']['fra']['common'])
    t=html.unescape(re.sub('<[^>]+>',' ',g(FB[k][1],G,'Elevation','highest point','text') or '')); t=re.split(r';|note',t)[0]
    pk=re.sub(r'\s+',' ',re.sub(r'\(.*?\)|[\d,.]+ ?m?\s*$','',t.strip())).strip(' ,-')
    if re.search(r'unnamed|location|on |near|point |hill|of ',pk,re.I) or len(pk)>34 or re.search(r'\d',pk.replace('K2','')): pk=''
    pk={'US':'Denali','AR':'Aconcagua','ES':'Teide','CL':'Ojos del Salado','CH':'Pointe Dufour','CM':'Mont Cameroun','PT':'Montagne du Pico','UG':'Pic Marguerite','CD':'Pic Marguerite','GR':'Mont Olympe','RU':'Elbrouz','VA':'','SA':'','JP':'Mont Fuji','EG':'Mont Sainte-Catherine','TR':'Mont Ararat','IT':'Mont Blanc de Courmayeur','ZA':''}.get(a2,re.sub(r'^(Mount|Mt\.) ','Mont ',re.sub('^Gora ','',pk)))
    d=dict(c=cap,l=', '.join(i['lan'][:5]),u=', '.join(i['cur'][:2]),n=[keys.index(b) for b in c['borders'] if b in keys],s=x['s'],m=x['m'],p=x['p'])
    if pk: d['k']=pk
    if x['t'] or not x['s']: d['t']=1
    if a2 in('IL','PS') or pl(cap) in pl(nm) or pl(nm) in pl(cap): d['q']=1
    return d
countries=[[ISO[k]['cca2'],NAME.get(k,ISO[k]['translations']['fra']['common']),REG[ISO[k]['region']],info(k)] for k in keys]
exec(open('/tmp/w/build/expl.py').read())
def r4(v): return None if v is None else (int(float(f'{v:.6g}')) if abs(v)>=1000 else float(f'{v:.5g}'))
cats=[]
for c in CATS:
    o=c.pop('o'); n=sum(1 for v in o.values() if not(c['z'] and v<=0))
    c['k'],c['x']=expl(c); c={k:v for k,v in c.items() if v not in(None,0)}; c['v']=[r4(o.get(k)) for k in keys]; cats.append(c)
    s=sorted(((v,k) for k,v in o.items()),reverse=not c.get('asc'))
    print(f"{c['id']:14} {n:4} {c['y'][:30]:30} {[k+' '+format(v,'.4g') for v,k in s[:6]]} FRA {o.get('FRA')}")
assert len({c['id'] for c in cats})==len(cats)
print(len(cats),'catégories',len(countries),'pays')
import hashlib,glob
B='/tmp/w/build/';OUT='/tmp/w/out/'
for o in('pwa/','art/'):
    os.makedirs(OUT+o,exist_ok=True)
    for f in glob.glob(OUT+o+'*-*.js'): os.remove(f)
exec(open(B+'decks.py').read())
DK=decks(countries)
exec(open(B+'src.py').read());sources(cats,DK)
for d in DK: print(d['id'],len(d['items']),'éléments',len(d['cats']),'catégories')
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
data=J(dict(ver=int(os.environ.get('VER','1')),when='décembre 2026',countries=countries,rest=geo_['rest'],cats=cats)).replace('},{"id"','},\n{"id"')
dt='window.DECKS='+J(DK)+';'; dn='d-'+hashlib.sha1(dt.encode()).hexdigest()[:8]+'.js'
for o in('pwa/','art/'): open(OUT+o+dn,'w').write(dt)
exec(open(B+'fus_out.py').read())
def mots():
    T=[]
    for l in open(B+'data/mots.txt'):
        l=l.strip()
        if l.startswith('# '): T.append(l[2:].split('|')+[''])
        elif l: T[-1][2]=l
    n=[p for t in T for p in t[2].split(', ')]; assert all(p.count('/')==1 for p in n) and len(set(n))==len(n)
    print('undercover',len(n),'paires'); return json.dumps(T,ensure_ascii=False)
ft=fusee(); fn_='f-'+hashlib.sha1(ft.encode()).hexdigest()[:8]+'.js'
for o in('pwa/','art/'): open(OUT+o+fn_,'w').write(ft)
PK=packs([OUT+'pwa/',OUT+'art/'])
print(dn,len(dt)//1024,'Ko')
font=base64.b64encode(open('/tmp/w/font/package/files/baloo-2-latin-wght-normal.woff2','rb').read()).decode()
css="@font-face{font-family:'Baloo 2 Variable';font-weight:400 800;src:url(data:font/woff2;base64,"+font+") format('woff2')}\n"+open(B+'app.css').read()
def page(pwa):
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Planète huit</title>
<meta name="claude:search" content="Jeu de culture générale pour téléphone, en français : géographie, animaux et sport. Huit pays, animaux ou sportifs arrivent un par un et on place chacun dans un classement ; le plus petit total gagne. Grilles prêtes, aléatoires ou composées, partie parfaite affichée à la fin. Écran violet, carte blanche, drapeaux. Du même genre que GeoHunter.">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#6d3fc4">
{'<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Planète 8">' if pwa else ''}
<style>{css}</style></head><body><div id="app"></div>
<script src="{dn}"></script><script src="{fn_}"></script>
<script>const DATA={data},PACKS={J(PK)};</script>
<script>{open(B+'app.js').read().replace('//@FUSEE',open(B+'fusee.js').read()).replace('//@JOUR',open(B+'jour.js').read().replace('@@DB',os.environ.get('DB',open(B+'db.txt').read().strip()))).replace('//@UNDER',open(B+'undercover.js').read().replace('@@MOTS',mots())).replace('//@CHALL',open(B+'challenge.js').read().replace('@@SVER',hashlib.sha1((data+dt+ft).encode()).hexdigest()[:8]+'-2'))}</script></body></html>'''
os.makedirs(OUT+'pwa',exist_ok=True);os.makedirs(OUT+'art',exist_ok=True)
import hashlib
h=hashlib.sha1(page(1).encode()).hexdigest()[:10]
open(OUT+'pwa/sw.js','w').write(open(B+'sw.js').read().replace('@@C',h).replace('@@F',json.dumps(['./','index.html','manifest.webmanifest','icon-180.png','icon-512.png',dn,fn_])).replace('@@P',json.dumps(PK)))
json.dump(dict(name='Planète huit',short_name='Planète 8',lang='fr',start_url='./',scope='./',display='standalone',orientation='portrait',background_color='#40207f',theme_color='#6d3fc4',icons=[dict(src='icon-180.png',sizes='180x180',type='image/png'),dict(src='icon-512.png',sizes='512x512',type='image/png')]),open(OUT+'pwa/manifest.webmanifest','w'),ensure_ascii=False)
open(OUT+'pwa/index.html','w').write(page(1));open(OUT+'art/index.html','w').write(page(0))
print(os.path.getsize(OUT+'art/index.html')//1024,'Ko')
