#!/usr/bin/env python3
"""Génère /tmp/w/src/fus/geo.json. Données : fus_geo_get.py puis fus_geo_get2.py (puis ce script, relançable)."""
import json,re,sys,unicodedata,subprocess,time,os
sys.path.insert(0,'/tmp/w/build'); from fus_fb import load, strip
O='/tmp/w/build/data/fusgeo/'
def L(n): return [{k:v['value'] for k,v in b.items()} for b in json.load(open(O+n+'.json'))['results']['bindings']]
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
def raw(n): return open(O+'wp_'+n+'.txt').read()
D=json.load(open('/tmp/w/build/data/fus_DATA.json')); C=D['countries']; deck=json.load(open('/tmp/w/src/vil/deck.json'))['items']
CAT={c['id']:c['v'] for c in D['cats']}
ISO=[c[0] for c in C]; IDX={c:i for i,c in enumerate(ISO)}
def S(s): return set(s.split())
FB=load(); FB.setdefault('FR',json.load(open('/tmp/w/src/factbook.json-master/europe/fr.json')))
MC={x['cca2']:x for x in json.load(open('/tmp/w/src/countries.json'))}

E={}; ORDER=['pays','capitale','ville','region','departement','ile','mer','fleuve','montagne']
def add(n,p,t,al=(),**attr):
    k=norm(n); e=E.setdefault(k,{'n':n,'p':0,'al':[],'r':{}})
    e['p']=max(e['p'],int(p)); e['r'].setdefault(t,{}).update(attr)
    for a in al:
        if norm(a)!=k and a not in e['al']: e['al'].append(a)
    return k

# ---------- pays ----------
wd={}
for r in L('countries'): wd[r['iso']]=max(wd.get(r['iso'],0),int(r['s']))
ALC={'US':['USA','Etats-Unis d Amerique','Amerique'],'GB':['Angleterre','UK','Grande Bretagne'],'CD':['Republique democratique du Congo','RDC','Zaire'],'CG':['Congo Brazzaville'],'MM':['Myanmar'],'BY':['Belarus'],'SZ':['Swaziland'],'CZ':['Republique tcheque'],'AE':['Emirats','EAU'],'NL':['Hollande'],'MK':['Macedoine'],'CF':['Republique centrafricaine'],'PG':['Papouasie Nouvelle Guinee'],'VC':['Saint Vincent et les Grenadines'],'KN':['Saint Kitts et Nevis','Saint Christophe et Nieves'],'DO':['Dominicaine'],'BA':['Bosnie'],'TL':['Timor Leste'],'CV':['Cabo Verde'],'VN':['Vietnam'],'KP':['Coree du Nord'],'KR':['Coree'],'VA':['Saint Siege'],'CI':['Ivory Coast'],'SB':['Salomon'],'MH':['Marshall'],'SR':['Suriname'],'KG':['Kirghizie'],'MD':['Moldova']}
CK={}
for c in C: CK[c[0]]=add(c[1],wd[c[0]],'pays',ALC.get(c[0],()),iso=c[0])

# ---------- capitales et villes ----------
INFO={}
for f in sorted(os.listdir(O)):
    if f.startswith('cityinfo'):
        for r in L(f[:-5]): INFO[r['i'].split('/')[-1]]=r
capq=json.load(open(O+'capq.json'))
ALV={'Pékin':['Beijing'],'Kiev':['Kyiv'],'Mumbai':['Bombay'],'Hô-Chi-Minh-Ville':['Saigon'],'Dacca':['Dhaka'],'Washington':['Washington DC'],'Mexico':['Mexico City'],'Pusan':['Busan'],'Astana':['Nour Soultan'],'Sri Jayawardenapura Kotte':['Kotte'],'Valence (Espagne)':['Valence','Valencia'],'La Mecque':['Mecque'],'Saint-Denis de La Réunion':['Saint Denis'],'Santiago du Chili':['Santiago'],'N\'Djaména':['Ndjamena']}
cont={c[0]:c[2] for c in C}
OVER={'PF':('Océanie','FR'),'NC':('Océanie','FR'),'RE':('Afrique','FR'),'MQ':('Amériques','FR'),'GL':('Amériques','DK')}
def coord(q):
    m=re.match(r'Point\(([-\d.]+) ([-\d.]+)',INFO.get(q,{}).get('coord',''))
    return (float(m[1]),float(m[2])) if m else None
def city(name,q,iso,t,extra=0,dk=None):
    i=INFO.get(q,{}); z=OVER.get(iso,(None,iso))[1]
    pop=max(extra,int(float(i.get('pop',0))))
    co=coord(q)
    if dk:
        pop=max(pop if not dk['v'].get('pop') else 0,dk['v'].get('pop') or 0,dk['v'].get('agglo') or 0); co=(dk['p'][0],dk['p'][1])
    old=E.get(norm(name),{}).get('r',{}).get(t,{})
    p=i.get('s') or (dk['v']['celeb'] if dk else 0)
    add(name,p,t,ALV.get(name,()),z=z,ct=OVER.get(iso,(cont.get(iso),))[0] or cont.get(iso),pop=max(pop,old.get('pop',0)),co=co or old.get('co'),en=i.get('e',''),iso=iso)
    return norm(name)
DCAP={}  # (iso,nom) des capitales
for key,q in capq.items():
    iso,name=key.split('|'); name=name.replace('Ramallah (siège du gouvernement)','Ramallah')
    city(name,q,iso,'capitale'); DCAP[norm(name)]=iso
for x in deck:
    name={'Saint-Denis de La Réunion':'Saint-Denis de La Réunion'}.get(x['nom'],x['nom'])
    if norm(name) in DCAP: city(name,x['q'],x['z'],'capitale',dk=x)
    else: city(name,x['q'],x['z'],'ville',dk=x)

# ---------- régions et départements ----------
REG=['Auvergne-Rhône-Alpes','Bourgogne-Franche-Comté','Bretagne','Centre-Val de Loire','Corse','Grand Est','Hauts-de-France','Île-de-France','Normandie','Nouvelle-Aquitaine','Occitanie','Pays de la Loire',"Provence-Alpes-Côte d'Azur",'Guadeloupe','Martinique','Guyane','La Réunion','Mayotte']
ALR={"Provence-Alpes-Côte d'Azur":['PACA'],'La Réunion':['Reunion'],'Centre-Val de Loire':['Centre']}
rr={r['dLabel']:r for r in L('regions')}
for n in REG: add(n,rr[n]['s'],'region',ALR.get(n,()))
dep={}
for r in L('dept'):
    c=r['code']
    if not re.fullmatch(r'\d\d|2A|2B|97[12346]',c) or c=='99' or int(r['s'])<20: continue
    d=dep.setdefault(c,{'n':r['dLabel'],'s':0,'pop':0,'cap':r.get('capLabel',''),'reg':r['regLabel'] if r.get('regLabel') in REG else ''})
    d['s']=max(d['s'],int(r['s'])); d['pop']=max(d['pop'],int(float(r.get('pop',0))))
    if r.get('regLabel') in REG: d['reg']=r['regLabel']
dep['75'].update(reg='Île-de-France',cap='Paris')
for c,n in (('971','Guadeloupe'),('972','Martinique'),('973','Guyane'),('974','La Réunion'),('976','Mayotte')): dep[c]['reg']=n; dep[c]['n']=n
dep['69']['n']='Rhône'; dep['69']['pop']=1893692
assert len(dep)==101,len(dep)
for c,d in dep.items():
    assert d['reg'] in REG,(c,d)
    add(d['n'],d['s'],'departement',code=c,pop=d['pop'],reg=d['reg'])
DK={c:norm(d['n']) for c,d in dep.items()}

# ---------- éléments naturels (p = sitelinks Wikidata par titre Wikipédia) ----------
def sitelinks(titles,name):
    f=O+name+'.json'
    have=set()
    if os.path.exists(f): have={r['t'] for r in L(name)}
    if not set(titles)<=have:
        sp='SELECT ?t ?s ?h WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t. ?i wikibase:sitelinks ?s OPTIONAL{?i wdt:P2044 ?h} }'%' '.join(json.dumps(t,ensure_ascii=False)+'@fr' for t in titles)
        subprocess.run(['curl','-s','-m','90','https://query.wikidata.org/sparql','-H','Accept: application/sparql-results+json','-A','planete-huit-build/1.0','--data-urlencode','query='+sp,'-o',f],check=True); time.sleep(1.2)
    return {r['t']:r for r in L(name)}
def pmap(src,titles,fallback):
    known={r['rLabel']:r for r in L(src)}
    miss=[fallback.get(t,t) for t in titles if t not in known]
    got=sitelinks(miss,'p_'+src) if miss else {}
    out={}
    for t in titles:
        r=known.get(t) or got.get(fallback.get(t,t))
        if not r: print('SANS P',src,t); continue
        out[t]=dict(r,s=int(r['s']))
    return out

# fleuves : nom|continent|balises
RIV='''Nil|Af|med cap
Amazone|AS|atl long BR
Danube|Eu|noire cap long DE
Rhin|Eu|nord DE FR
Volga|Eu|casp long RU
Mississippi|AN|atl long US
Gange|As|long IN
Congo|Af|atl long cap
Yangzi Jiang|As|long CN
Indus|As|long IN CN
Niger|Af|atl long cap
fleuve Jaune|As|long CN
Euphrate|As|long
Tamise|Eu|nord cap
Seine|Eu|cap FR
Tigre|As|cap
Dniepr|Eu|noire long cap RU
Jourdain|As|
Elbe|Eu|nord DE
Vistule|Eu|cap PL
Mékong|As|long CN cap
Amour|As|long CN RU
Brahmapoutre|As|long CN IN
Ob|As|long RU
Léna|As|long RU
Oural|Eu As|casp long RU
Zambèze|Af|long
Pô|Eu|med IT
rivière Missouri|AN|long US
Don|Eu|RU
Rhône|Eu|med FR
Loire|Eu|atl FR
Oder|Eu|DE PL
Ienisseï|As|long RU
Tibre|Eu|med cap IT
Dniestr|Eu|noire
Tage|Eu|atl cap ES
fleuve Saint-Laurent|AN|atl long US
Amou-Daria|As|long
Orénoque|AS|atl long
Yamunâ|As|IN cap
Colorado|AN|long US
Irtych|As|long CN RU
Nil Bleu|Af|cap
Syr-Daria|As|long
Meuse|Eu|nord FR
Fleuve Yukon|AN|long US
Hudson|AN|atl US
Douro|Eu|atl ES
fleuve Columbia|AN|long US
Main|Eu|DE
Èbre|Eu|med ES
río Grande|AN|atl long US
Orange|Af|atl long
Limpopo|Af|
Paraná|AS|atl long BR
Moselle|Eu|DE FR
rivière Ohio|AN|US
Murray|Oc|long
Irrawaddy|As|long
Vltava|Eu|cap
Sénégal|Af|atl
Moskova|Eu|cap RU
Gambie|Af|atl cap
Garonne|Eu|atl FR ES
Paraguay|AS|long cap BR
Inn|Eu|DE
fleuve Mackenzie|AN|
Guadalquivir|Eu|atl ES
Okavango|Af|
Escaut|Eu|nord FR
río Magdalena|AS|
Volta|Af|atl
Oubangui|Af|cap
Chao Phraya|As|cap
Potomac|AN|US cap
Darling|Oc|
Saône|Eu|FR
rio São Francisco|AS|atl long BR'''
RNAME={'fleuve Jaune':('Fleuve Jaune',['Huang He','Jaune']),'Yangzi Jiang':('Yangzi Jiang',['Yangtse','Yang Tse','fleuve Bleu']),'rivière Missouri':('Missouri',[]),'fleuve Saint-Laurent':('Saint-Laurent',[]),'Fleuve Yukon':('Yukon',[]),'fleuve Columbia':('Columbia',[]),'río Grande':('Rio Grande',[]),'rivière Ohio':('Ohio',[]),'fleuve Mackenzie':('Mackenzie',[]),'río Magdalena':('Magdalena',['Rio Magdalena']),'rio São Francisco':('São Francisco',['Sao Francisco']),'Yamunâ':('Yamuna',[])}
rows=[l.split('|') for l in RIV.split('\n')]
pm=pmap('rivers',[r[0] for r in rows],{})
for n,ct,tags in rows:
    nm,al=RNAME.get(n,(n,[]))
    if n in pm: add(nm,pm[n]['s'],'fleuve',al,ct=S(ct),tags=S(tags))

# montagnes : nom|continent|pays|balises|altitude
MNT='''Everest|As|CN NP|himal|8849
mont Fuji|As|JP|volc|3776
Vésuve|Eu|IT|volc|1281
mont Blanc|Eu|IT FR|alpes|4806
Etna|Eu|IT|volc|3403
Aconcagua|AS|AR|andes|6962
Elbrouz|Eu|RU|volc|5642
mont Ararat|As|TR|volc|5137
mont Olympe|Eu|GR||2918
K2|As|PK CN||8611
Teide|Eu Af|ES|volc|3715
Kangchenjunga|As|IN NP|himal|8586
Denali|AN|US||6190
Krakatoa|As|ID|volc|813
Cervin|Eu|IT CH|alpes|4478
mont Kailash|As|CN|himal|6638
Nanga Parbat|As|PK|himal|8126
Dhaulagiri|As|NP|himal|8167
mont Sinaï|As Af|EG||2285
Makalu|As|CN NP|himal|8485
mont Kenya|Af|KE|volc|5199
mont Athos|Eu|GR||2033
Mauna Kea|Oc AN|US|volc|4207
Lhotse|As|CN NP|himal|8516
mont Kosciuszko|Oc|AU||2228
Cho Oyu|As|CN NP|himal|8188
Chimborazo|AS|EC|volc andes|6263
Manaslu|As|NP|himal|8163
mont Saint Helens|AN|US|volc|2549
Merapi|As|ID|volc|2968
mont Damavand|As|IR|volc|5610
Ben Nevis|Eu|GB||1345
Shishapangma|As|CN|himal|8027
mont Paektu|As|CN KP|volc|2744
Puncak Jaya|Oc As|ID||4884
mont Logan|AN|CA||5959
Zugspitze|Eu|AT DE|alpes|2962
Tambora|As|ID|volc|2722
Popocatepetl|AN|MX|volc|5393
montagne de la Table|Af|ZA||1085
Mayon|As|PH|volc|2462
mont Kinabalu|As|MY||4095
Pinatubo|As|PH|volc|1486
Aoraki/Mont Cook|Oc|NZ||3724
mont Rainier|AN|US|volc|4389
mont Erebus|An|AQ|volc|3794
Cotopaxi|AS|EC|volc andes|5897
montagne Pelée|AN|FR|volc|1397
Hekla|Eu|IS|volc|1491
Annapurna|As|NP|himal|8091
Kilimandjaro|Af|TZ|volc|5895
Mauna Loa|Oc AN|US|volc|4169
Grossglockner|Eu|AT|alpes|3798
Triglav|Eu|SI|alpes|2864
mont Whitney|AN|US||4421
Eiger|Eu|CH|alpes|3967
Jungfrau|Eu|CH|alpes|4158
Nyiragongo|Af|CD|volc|3470
Aneto|Eu|ES||3404
Mont Ventoux|Eu|FR|alpes|1910
Puy de Dôme|Eu|FR|volc|1465
Piton de la Fournaise|Af|FR|volc|2632
Vignemale|Eu|FR ES||3298
mont Cameroun|Af|CM|volc|4040'''
MNAME={'Aoraki/Mont Cook':('Mont Cook',['Aoraki']),'mont Fuji':('Mont Fuji',['Fuji','Fujiyama']),'mont Blanc':('Mont Blanc',[]),'Cervin':('Cervin',['Matterhorn']),'Kilimandjaro':('Kilimandjaro',['Kilimanjaro']),'montagne de la Table':('Montagne de la Table',['Table Mountain']),'montagne Pelée':('Montagne Pelée',['Pelee']),'Puncak Jaya':('Puncak Jaya',['Carstensz']),'Denali':('Denali',['McKinley']),'Elbrouz':('Elbrouz',['Elbrus'])}
rows=[l.split('|') for l in MNT.split('\n')]
pm=pmap('mounts',[r[0] for r in rows],{'Kilimandjaro':'Kilimandjaro','Mont Ventoux':'Mont Ventoux'})
for n,ct,iso,tags,alt in rows:
    nm,al=MNAME.get(n,(n[0].upper()+n[1:],[]))
    if n in pm: add(nm,pm[n]['s'],'montagne',al,ct=S(ct),cs=S(iso),tags=S(tags),alt=int(alt))

# îles : nom|eaux|pays ; eaux : med atl pac ind car balt arct manche
ISL='''Grande-Bretagne|atl manche|GB
Irlande|atl|IE
Java|ind pac|ID
île de Pâques|pac|CL
Sumatra|ind|ID
Crète|med|GR
Bornéo|pac|ID MY BN
Nouvelle-Guinée|pac|ID PG
Kyushu|pac|JP
Shikoku|pac|JP
Honshu|pac|JP
Hokkaido|pac|JP
Célèbes|pac|ID
Majorque|med|ES
Minorque|med|ES
Ibiza|med|ES
Hispaniola|atl car|HT DO
Tahiti|pac|FR
Luçon|pac|PH
Mindanao|pac|PH
Sakhaline|pac|RU
Rhodes|med|GR
Bali|ind|ID
Timor|ind|TL ID
Corfou|med|GR
Lesbos|med|GR
Santorin|med|GR
Mykonos|med|GR
Sicile|med|IT
Sardaigne|med|IT
Corse|med|FR
île d'Elbe|med|IT
Capri|med|IT
Chypre|med|CY
Malte|med|MT
Djerba|med|TN
Lampedusa|med|IT
Terre-Neuve|atl|CA
Gotland|balt|SE
Bornholm|balt|DK
île de Baffin|arct|CA
Groenland|arct atl|DK
Islande|atl arct|IS
Spitzberg|arct|NO
Socotra|ind|YE
Grande Canarie|atl|ES
Tenerife|atl|ES
Lanzarote|atl|ES
Fuerteventura|atl|ES
Madère|atl|PT
Sainte-Hélène|atl|GB
Okinawa|pac|JP
La Réunion|ind|FR
Mayotte|ind|FR
Maurice|ind|MU
Madagascar|ind|MG
Sri Lanka|ind|LK
Zanzibar|ind|TZ
Taïwan|pac|TW
Tasmanie|pac ind|AU
Guam|pac|US
Guadeloupe|car atl|FR
Martinique|car atl|FR
Cuba|car|CU
Jamaïque|car|JM
Barbade|car atl|BB
Trinité|car atl|TT
Porto Rico|car atl|US
Jersey|manche atl|GB
Guernesey|manche atl|GB
île de Wight|manche|GB
île de Ré|atl|FR
île d'Oléron|atl|FR
Belle-Île-en-Mer|atl|FR'''
rows=[l.split('|') for l in ISL.split('\n')]
FALL={'Taïwan':'Taïwan (île)','Maurice':'Île Maurice','Trinité':'Île de la Trinité','Barbade':'Barbade','Groenland':'Groenland','Zanzibar':'Unguja','Corse':'Corse','Irlande':'Irlande (île)','île de Ré':'Île de Ré',"île d'Oléron":"Île d'Oléron",'Honshu':'Honshū','Hokkaido':'Hokkaidō','Madère':'Île de Madère','Jersey':'Jersey'}
FALL.update({'Sainte-Hélène':'Sainte-Hélène (île)','Belle-Île-en-Mer':'Belle-Île-en-Mer'})
exist={n for n,_,_ in rows if norm(n) in E}
pm=pmap('islands',[r[0] for r in rows if r[0] not in exist],FALL)
for n,w,iso in rows:
    nm=n[0].upper()+n[1:]
    if norm(n) in E: add(nm,0,'ile',w=S(w),cs=S(iso))
    elif n in pm: add(nm,pm[n]['s'],'ile',['Belle Ile'] if n.startswith('Belle') else (),w=S(w),cs=S(iso))

WAT={'car atl':'DM GD LC VC AG KN BB TT HT DO CU JM','atl':'BS CV ST GB IE IS','pac':'NR WS TO FJ VU SB KI TV PW MH FM JP PH NZ PG SG TW','ind':'BH MV SC KM MU MG LK','pac ind':'ID TL','med':'CY MT'}
for w,l in WAT.items():
    for i in l.split():
        r=E[CK[i]]['r'].setdefault('ile',{'w':set(),'cs':set()})
        r['w']|=S(w); r['cs'].add(i)

# mers et océans : nom|balises
SEA='''océan Atlantique|EU AM AF FR
océan Pacifique|AS AM
océan Indien|AS AF
océan Arctique|EU AM AS
océan Austral|
mer Méditerranée|EU AS AF FR
mer Noire|EU AS
mer Caspienne|EU AS
mer du Nord|EU FR
mer Rouge|AS AF
mer Baltique|EU
mer des Caraïbes|AM
mer Adriatique|EU
mer Égée|EU AS
mer de Chine méridionale|AS
mer d'Arabie|AS
mer d'Azov|EU
Manche|EU FR
golfe Persique|AS
mer de Béring|AS AM
mer Tyrrhénienne|EU
mer d'Irlande|EU
mer Jaune|AS
golfe de Finlande|EU
mer de Java|AS
mer de Kara|AS
mer de Tasman|
mer Celtique|EU FR
mer des Sargasses|AM
mer Morte|AS
mer d'Aral|AS
mer Ionienne|EU
mer du Japon|AS
mer de Corail|
mer de Norvège|EU
mer de Barents|EU
golfe du Mexique|AM
golfe du Bengale|AS
golfe de Gascogne|EU FR'''
rows=[l.split('|') for l in SEA.split('\n')]
pm=pmap('seas',[r[0] for r in rows],{'mer Ionienne':'Mer Ionienne','mer Morte':'Mer Morte',"mer d'Aral":"Mer d'Aral",'mer du Japon':'Mer du Japon','mer de Corail':'Mer de Corail','mer de Norvège':'Mer de Norvège','mer de Barents':'Mer de Barents','golfe du Mexique':'Golfe du Mexique','golfe du Bengale':'Golfe du Bengale','golfe de Gascogne':'Golfe de Gascogne','mer Rouge':'Mer Rouge','mer Noire':'Mer Noire','mer Jaune':'Mer Jaune','mer Baltique':'Mer Baltique','mer Méditerranée':'Mer Méditerranée'})
for n,tags in rows:
    nm=n[0].upper()+n[1:]; al=[re.sub(r"^(océan |mer |golfe )(d'|de |des |du )?",'',n)]
    if n in pm: add(nm,pm[n]['s'],'mer',[a[0].upper()+a[1:] for a in al if a not in ('Nord','Japon','Mexique','Bengale','Norvège','Irlande','Chine méridionale','Finlande','Java','Corail','Gascogne')],tags=S(tags))

# ---------- index ----------
keys=list(E); KI={k:i for i,k in enumerate(keys)}
def ctype(e): return next(t for t in ORDER if t in e['r'])
Q=[]; seen=set()
def role(e,t):
    if t=='ville':
        a=dict(e['r'].get('ville',{})); a.update(e['r'].get('capitale',{}))
        return a if ('ville' in e['r'] or 'capitale' in e['r']) else None
    return e['r'].get(t)
NT={t:sum(1 for e in E.values() if role(e,t) is not None) for t in ORDER}
SKIP=[]
def q(text,t,d,ks,model):
    a=sorted({KI[k] for k in ks})
    for i in a: assert role(E[keys[i]],t) is not None,(text,E[keys[i]]['n'])
    if not 6<=len(a)<=0.62*NT[t]: SKIP.append((text,len(a),NT[t])); return
    assert text not in seen; seen.add(text)
    Q.append({'t':text,'c':t,'d':d,'a':a,'m':model})
def qa(text,t,d,pred,model):
    q(text,t,d,[k for k,e in E.items() if role(e,t) is not None and pred(role(e,t),e)],model)
def qc(text,isos,d,model): q(text,'pays',d,[CK[i] for i in isos],model)

# ---------- consignes pays ----------
cv=lambda cat,i: CAT[cat][IDX[i]]
def where(f): return [i for i in ISO if f(i)]
def top(cat,n,asc=False):
    v=sorted([i for i in ISO if cv(cat,i) not in (None,0)],key=lambda i:cv(cat,i),reverse=not asc); return v[:n]
for ct,txt,d in (('Afrique',"Un pays d'Afrique",1),('Asie',"Un pays d'Asie",1),('Europe',"Un pays d'Europe",1),('Amériques',"Un pays d'Amérique (du Nord, centrale ou du Sud)",1),('Océanie',"Un pays d'Océanie",2)):
    qc(txt,where(lambda i:cont[i]==ct),d,'continent')
def sub(*s): return where(lambda i:MC[i].get('subregion') in s)
SA=sub('South America'); CAR=sub('Caribbean'); CAM=sub('Central America')+['MX']
qc("Un pays d'Amérique du Sud",SA,1,'zone'); qc("Un pays des Caraïbes (une île ou un archipel de la mer des Antilles)",CAR,2,'zone')
qc("Un pays d'Amérique centrale ou le Mexique",CAM,2,'zone')
qc("Un pays d'Afrique de l'Ouest",sub('Western Africa')+[],2,'zone'); qc("Un pays d'Afrique de l'Est",sub('Eastern Africa'),3,'zone')
qc("Un pays du Moyen-Orient",S('SA YE OM AE QA BH KW IQ IR SY LB JO IL PS TR EG CY'),2,'zone')
N={c[0]:{ISO[j] for j in c[3]['n']} for c in C}; N['BR']|={'FR'}
for i,txt,d in [('CN','de la Chine',1),('BR','du Brésil',1),('DE',"de l'Allemagne",1),('RU','de la Russie',2),('FR','de la France métropolitaine',1),('AT',"de l'Autriche",2),('TR','de la Turquie',2),('CD','de la République démocratique du Congo',3),('RS','de la Serbie',3),('TZ','de la Tanzanie',3),('ZM','de la Zambie',3),('ML','du Mali',3),('NE','du Niger (le pays)',3),('SD','du Soudan',3),('IN',"de l'Inde",2),('IR',"de l'Iran",2),('SA',"de l'Arabie saoudite",2),('HU','de la Hongrie',3),('DZ',"de l'Algérie",2),('LY','de la Libye',2),('AF',"de l'Afghanistan",3),('TD','du Tchad',3),('ET',"de l'Éthiopie",3)]:
    qc('Un pays qui a une frontière terrestre avec %s'%txt.replace('de la ','la ').replace('de l\'','l\'').replace('du ','le ') if False else 'Un pays voisin %s (frontière terrestre)'%txt,N[i],d,'frontiere')
locked=S(' '.join(i for i in ISO if MC[i].get('landlocked')))|{'XK'}
qc("Un pays sans aucun accès à la mer",locked,2,'geo')
qc("Un pays d'Afrique sans accès à la mer",[i for i in locked if cont[i]=='Afrique'],2,'geo')
qc("Un pays d'Europe sans accès à la mer",[i for i in locked if cont[i]=='Europe'],2,'geo')
island=S(' '.join(i for i in ISO if not N[i] and i not in locked))|S('GB IE HT DO ID PG TL BN')
qc("Un pays situé sur une ou plusieurs îles",island,1,'geo')
qc("Un pays insulaire d'Asie",[i for i in island if cont[i]=='Asie'],2,'geo')
def cur(w): return where(lambda i:w in C[IDX[i]][3]['u'].lower())
qc("Un pays qui utilise l'euro",where(lambda i:C[IDX[i]][3]['u']=='euro'),1,'monnaie')
qc("Un pays dont la monnaie s'appelle « dollar » (ou qui utilise le dollar américain)",cur('dollar')+['ZW'],2,'monnaie')
qc("Un pays dont la monnaie s'appelle « franc »",cur('franc'),2,'monnaie')
qc("Un pays dont la monnaie s'appelle « peso »",cur('peso'),2,'monnaie')
qc("Un pays dont la monnaie s'appelle « dinar »",cur('dinar'),2,'monnaie')
qc("Un pays dont la monnaie s'appelle « livre »",[i for i in cur('livre') if i!='PS'],3,'monnaie')
FR=S('BJ CD CG FR GA CI MC SN TG BE BI CM CA CF TD KM DJ GQ HT LU MG RW SC CH VU GN')
qc("Un pays où le français est une langue officielle",FR,1,'langue')
qc("Un pays d'Afrique où le français est une langue officielle",[i for i in FR if cont[i]=='Afrique'],2,'langue')
def lang(c): return where(lambda i:c in MC[i].get('languages',{}))
qc("Un pays d'Afrique où l'anglais est une langue officielle",[i for i in lang('eng') if cont[i]=='Afrique'],2,'langue')
ES=S('MX CO ES AR PE VE CL GT EC BO CU DO HN PY SV NI CR PA UY GQ')
qc("Un pays où l'espagnol est la langue officielle ou l'une d'elles",ES,1,'langue')
qc("Un pays où l'arabe est une langue officielle",lang('ara'),2,'langue')
qc("Un pays où le portugais est une langue officielle",lang('por'),2,'langue')
pop=lambda i:cv('population',i)
qc("Un pays de plus de 100 millions d'habitants",where(lambda i:pop(i)>1e8),1,'population')
qc("Un pays de plus de 200 millions d'habitants",where(lambda i:pop(i)>2e8),2,'population')
qc("Un pays de moins d'un million d'habitants",where(lambda i:pop(i)<1e6),2,'population')
qc("Un pays de moins de 100 000 habitants",where(lambda i:pop(i)<1e5),3,'population')
qc("Un pays d'Europe de moins de 3 millions d'habitants",where(lambda i:cont[i]=='Europe' and pop(i)<3e6),3,'population')
qc("Un pays d'Europe de plus de 15 millions d'habitants",where(lambda i:cont[i]=='Europe' and pop(i)>15e6),2,'population')
qc("Un pays d'Afrique de plus de 40 millions d'habitants",where(lambda i:cont[i]=='Afrique' and pop(i)>4e7),2,'population')
qc("Un pays plus grand en superficie que la France métropolitaine",where(lambda i:i!='FR' and cv('superficie',i)>551700),2,'superficie')
qc("Un pays plus petit en superficie que la Belgique",where(lambda i:cv('superficie',i)<30500),2,'superficie')
qc("Un pays de plus de 2 millions de km²",where(lambda i:cv('superficie',i)>2e6),2,'superficie')
qc("Un pays d'Europe plus petit que la Suisse",where(lambda i:cont[i]=='Europe' and cv('superficie',i)<41000),3,'superficie')
qc("Un pays de plus de 400 habitants au km²",where(lambda i:(cv('densite',i) or 0)>400),3,'densite')
# organisations (factbook, recoupé avec Wikidata P463)
def org(code):
    r=[]
    for i,d in FB.items():
        t=strip(d.get('Government',{}).get('International organization participation',{}).get('text',''))
        if any(x.strip()==code for x in re.split(r'[,;]',t)): r.append(i)
    return set(r)
wm={}
for r in L('member'): wm.setdefault(r['org'].split('/')[-1],set()).add(r['iso'])
EU=S('AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE')
NATO=S('AL BE BG CA HR CZ DK EE FI FR DE GR HU IS IT LV LT LU ME NL MK NO PL PT RO SK SI ES SE TR GB US')
COMM=wm['Q7785']&set(ISO); ARAB=S('DZ BH KM DJ EG IQ JO KW LB LY MR MA OM PS QA SA SO SD SY TN AE YE')
for nm,mine,w in (('UE',EU,'Q458'),('OTAN',NATO,'Q7184'),('Ligue arabe',ARAB,'Q7172'),('Commonwealth',COMM,'Q7785')):
    print(nm,len(mine),'ecart wikidata',sorted(mine^(wm.get(w,set())&set(ISO))))
qc("Un pays membre de l'Union européenne",EU,1,'organisation'); qc("Un pays membre de l'OTAN",NATO,2,'organisation')
qc("Un pays membre de l'OTAN mais pas de l'Union européenne",NATO-EU,3,'organisation')
qc("Un pays de l'Union européenne qui n'utilise pas l'euro",[i for i in EU if C[IDX[i]][3]['u']!='euro'],3,'organisation')
qc("Un pays membre du Commonwealth",COMM,2,'organisation'); qc("Un pays d'Afrique membre du Commonwealth",[i for i in COMM if cont[i]=='Afrique'],3,'organisation')
qc("Un pays membre de la Ligue arabe",ARAB,2,'organisation')
qc("Un pays membre de l'OPEP (les exportateurs de pétrole)",S('DZ CG GQ GA IR IQ KW LY NG SA VE'),3,'organisation')
qc("Un pays membre de l'ASEAN (Asie du Sud-Est)",S('BN KH ID LA MY MM PH SG TH VN TL'),2,'organisation')
qc("Un pays membre du G20",S('AR AU BR CA CN FR DE IN ID IT JP MX RU SA ZA KR TR GB US'),2,'organisation')
mon=re.findall(r'\{\{(?:flag|flagu|flagcountry|flaglist)\|([^}|]+)',raw('List_of_current_monarchies'))
EN={MC[i]['name']['common']:i for i in ISO}; EN.update({'The Bahamas':'BS','Kingdom of Denmark':'DK','Kingdom of the Netherlands':'NL','Vatican City':'VA','Czech Republic':'CZ','Republic of the Congo':'CG','Democratic Republic of the Congo':'CD','Ivory Coast':'CI','East Germany':'DE','West Germany':'DE'})
MON={EN[m] for m in mon}
qc("Un pays dont le chef d'État est un roi, une reine, un émir, un sultan ou un prince (monarchie)",MON-{'VA'}|{'VA'},2,'regime')
qc("Une monarchie d'Europe",[i for i in MON if cont[i]=='Europe'],2,'regime')
qc("Une monarchie d'Asie",[i for i in MON if cont[i]=='Asie'],2,'regime')
qc("Un pays traversé par l'équateur (terre ou eaux territoriales)",S('EC CO BR ST GA CG CD UG KE SO ID MV KI'),2,'ligne')
qc("Un pays traversé par le tropique du Cancer",S('MX BS MR ML DZ NE LY EG SA AE OM IN BD MM CN TW'),3,'ligne')
qc("Un pays traversé par le tropique du Capricorne",S('NA BW ZA MZ MG AU CL AR PY BR'),3,'ligne')
qc("Un pays dont une partie est au nord du cercle polaire arctique",S('NO SE FI RU US CA DK IS'),2,'ligne')
qc("Un pays traversé par le méridien de Greenwich",S('GB FR ES DZ ML BF TG GH'),3,'ligne')
s=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',raw('Left-_and_right-hand_traffic'),flags=re.S)
LEFT=S('AG AU SC BS BD BB BT BW BN CY DM SZ FJ GD GY IN ID IE JM JP KE KI LS MW MY MV MT MU MZ NA NR NP NZ PK PG KN LC VC WS SC SG SB ZA LK SR TZ TH TL TO TT TV UG GB ZM ZW')
qc("Un pays où l'on roule à gauche",LEFT,2,'route')
qc("Un pays d'Asie où l'on roule à gauche",[i for i in LEFT if cont[i]=='Asie'],3,'route')
qc("Un pays d'Afrique où l'on roule à gauche",[i for i in LEFT if cont[i]=='Afrique'],3,'route')
qc("Un pays qui a remporté la Coupe du monde de football masculine (l'Angleterre = Royaume-Uni)",S('BR DE IT AR FR UY ES GB'),1,'sport')
qc("Un pays qui a joué au moins une finale de Coupe du monde de football (la Tchécoslovaquie compte pour la Tchéquie et la Slovaquie)",S('BR DE IT AR FR UY ES GB NL CZ SK HU SE HR'),2,'sport')
qc("Un pays qui a organisé (ou coorganisé) la Coupe du monde de football masculine, jusqu'en 2026",S('UY IT FR BR CH SE CL GB MX DE AR ES US KR JP ZA RU QA CA'),2,'sport')
qc("Un pays qui a remporté l'Euro de football (ou son héritier)",S('ES DE IT FR PT NL DK GR CZ SK RU'),2,'sport')
qc("Un pays qui a remporté la Coupe d'Afrique des nations de football",
   [EN.get(x,x) for x in []]+list(S('EG CM GH NG CI SN CD DZ ZM MA TN SD ET ZA CG')),3,'sport')
qc("Un pays qui a accueilli des Jeux olympiques d'été (jusqu'en 2024)",S('GR FR US GB SE BE NL DE FI AU IT JP MX CA RU KR ES CN BR'),2,'sport')
qc("Un pays qui a accueilli des Jeux olympiques d'hiver (jusqu'en 2026)",S('FR CH US DE NO IT AT JP BA CA RU KR CN'),3,'sport')
qc("Un des 20 pays qui ont gagné le plus de médailles aux Jeux olympiques d'été",top('medailles',20),2,'sport')
qc("Un des 20 premiers du classement FIFA masculin",top('football',20),2,'sport')
qc("Un des 20 premiers du classement mondial de rugby",top('rugby',20),3,'sport')
qc("Un pays riverain de la mer Méditerranée",S('AL DZ BA HR CY EG FR GR IL IT LB LY MT MC ME MA PS SI ES SY TN TR GB'),1,'mer')
qc("Un pays d'Afrique bordé par la Méditerranée ou la mer Rouge",S('MA DZ TN LY EG SD ER DJ'),2,'mer')
qc("Un pays bordé par la mer Noire",S('BG GE RO RU TR UA'),2,'mer')
qc("Un pays bordé par la mer Baltique",S('DK EE FI DE LV LT PL RU SE'),2,'mer')
qc("Un pays bordé par la mer Rouge",S('DJ EG ER IL JO SA SD YE'),3,'mer')
qc("Un pays bordé par le golfe Persique",S('IR IQ KW SA BH QA AE OM'),3,'mer')
qc("Un pays bordé par la mer du Nord",S('GB NO DK DE NL BE FR'),3,'mer')
qc("Un pays bordé par la mer des Caraïbes (îles comprises)",set(CAR)-S('BS BB')|S('CO CR GT HN MX NI PA VE BZ'),2,'mer')
for cat,n,txt,d in (('cafe',20,"Un des 20 plus gros producteurs de café au monde",2),('cacao',15,"Un des 15 plus gros producteurs de cacao",3),('riz',15,"Un des 15 plus gros producteurs de riz",2),('ble',15,"Un des 15 plus gros producteurs de blé",2),('mais',15,"Un des 15 plus gros producteurs de maïs",3),('bananes',15,"Un des 15 plus gros producteurs de bananes",3),('vin',15,"Un des 15 plus gros producteurs de vin",2),('petrole',15,"Un des 15 plus gros producteurs de pétrole",2),('or',15,"Un des 15 plus gros producteurs d'or",3),('tourisme',20,"Un des 20 pays qui accueillent le plus de touristes étrangers",2),('moutons',15,"Un des 15 pays qui élèvent le plus de moutons",3)):
    qc(txt,top(cat,n),d,'classement')
qc("Un pays qui compte au moins 20 sites au patrimoine mondial de l'UNESCO",where(lambda i:(cv('unesco',i) or 0)>=20),2,'classement')
qc("Un pays dont le plus haut sommet dépasse 6 000 mètres",where(lambda i:(cv('sommet',i) or 0)>6000),3,'relief')
qc("Un pays dont aucun point ne dépasse 500 mètres d'altitude",where(lambda i:cv('sommet',i) is not None and cv('sommet',i)<500),3,'relief')
# drapeaux (factbook, corrigé à la relecture)
FL={}
for i,d in FB.items():
    g=d['Government']; f=g.get('Flag') or g.get('Flag description')
    FL[i]=re.split(r'history:|meaning:|<strong>note',f['text'])[0]
    FL[i]=strip(FL[i]).replace('description:','').lower()
def flag(rx): return {i for i in ISO if i in FL and re.search(rx,FL[i])}
FL.setdefault('PS','black white green bands with red triangle')
def show(n,s): print('DRAPEAU',n,len(s),' '.join(sorted(s)))
green=flag(r'green')|S('PS EC NI SV HT PE FJ ES MX DO')
star=flag(r'\bstars?\b|pentagram|pentacle|southern cross')-S('')
cres=flag(r'crescent|crescent moon')
for n,s_ in (('vert',green),('etoile',star),('croissant',cres)): show(n,s_)
qc("Un pays dont le drapeau contient du vert",green,1,'drapeau')
qc("Un pays dont le drapeau porte au moins une étoile",star,1,'drapeau')
qc("Un pays dont le drapeau porte un croissant de lune",S('DZ AZ KM LY MY MV MR PK SG TN TR TM UZ NP BN'),2,'drapeau')
qc("Un pays dont le drapeau porte une croix bien visible",S('GB AU NZ FJ TV CH DK SE NO FI IS GE GR DO TO MT BI JM DM SK'),2,'drapeau')
qc("Un pays dont le drapeau n'a que du rouge et du blanc",S('AT BH CA CH DK GE ID JP LV MC PE PL QA SG TN TO TR'),3,'drapeau')
qc("Un pays dont le drapeau est fait de trois bandes verticales",S('FR IT BE IE RO TD ML GN CI NG MX CA PE AF AD MD SN CM GT MN VC BB'),2,'drapeau')
# noms
def starts(l): return where(lambda i:norm(C[IDX[i]][1]).startswith(l))
for l,d in (('a',1),('b',2),('c',1),('m',1),('s',1),('g',2),('t',2),('p',2)):
    qc("Un pays dont le nom commence par la lettre %s"%l.upper(),starts(l),d,'lettre')
qc("Un pays dont le nom se termine par « stan »",where(lambda i:norm(C[IDX[i]][1]).endswith('stan')),2,'nom')
qc("Un pays dont le nom ne compte que 4 lettres",where(lambda i:len(norm(C[IDX[i]][1]))==4),3,'nom')
qc("Un pays dont le nom français s'écrit en plusieurs mots (espaces ou traits d'union)",where(lambda i:re.search(r'[ -]',C[IDX[i]][1])),2,'nom')

# ---------- capitales ----------
CAPK=[k for k,e in E.items() if 'capitale' in e['r']]
def capiso(k): return {i for i in ISO if any(norm(re.sub(r' \(.*\)','',n))==k for n in [C[IDX[i]][3]['c']])} | {key.split('|')[0] for key in capq if norm(key.split('|')[1])==k}
def qk(text,d,pred,model): q(text,'capitale',d,[k for k in CAPK if pred(k,capiso(k))],model)
for ct,txt in (('Europe',"Une capitale d'Europe"),('Afrique',"Une capitale d'Afrique"),('Asie',"Une capitale d'Asie"),('Amériques',"Une capitale d'un pays d'Amérique"),('Océanie',"Une capitale d'un pays d'Océanie")):
    qk(txt,1,lambda k,s:any(cont[i]==ct for i in s),'cap-continent')
qk("Une capitale d'Amérique du Sud",2,lambda k,s:bool(s&set(SA)),'cap-zone')
qk("Une capitale d'un pays de l'Union européenne",1,lambda k,s:bool(s&EU),'cap-groupe')
qk("Une capitale d'un pays voisin de la France métropolitaine",1,lambda k,s:bool(s&N['FR']),'cap-groupe')
qk("Une capitale d'un pays voisin de la Russie",3,lambda k,s:bool(s&N['RU']),'cap-groupe')
qk("Une capitale d'un pays voisin de la Chine",3,lambda k,s:bool(s&N['CN']),'cap-groupe')
qk("Une capitale d'un pays où le français est langue officielle",2,lambda k,s:bool(s&FR),'cap-groupe')
qk("Une capitale d'un pays où l'on parle officiellement espagnol",2,lambda k,s:bool(s&ES),'cap-groupe')
qk("Une capitale d'un pays membre de la Ligue arabe",2,lambda k,s:bool(s&ARAB),'cap-groupe')
qk("Une capitale d'une monarchie",3,lambda k,s:bool(s&MON),'cap-groupe')
qk("Une capitale d'un pays insulaire",2,lambda k,s:bool(s&island),'cap-groupe')
qk("Une capitale d'un pays sans accès à la mer",3,lambda k,s:bool(s&locked),'cap-groupe')
for l,d in (('a',2),('b',1),('m',2),('p',2),('s',2),('k',3),('d',3),('t',3),('l',2)):
    qk("Une capitale dont le nom commence par la lettre %s"%l.upper(),d,lambda k,s:k.startswith(l),'cap-lettre')
qk("Une ville qui porte le même nom que son pays",2,lambda k,s:any(norm(C[IDX[i]][1])==k for i in s),'cap-nom')
co=lambda k:E[k]['r']['capitale']['co']
qk("Une capitale située dans l'hémisphère sud",2,lambda k,s:co(k)[1]<0,'cap-position')
qk("Une capitale située plus au nord que Paris",3,lambda k,s:co(k)[1]>48.86 and k!='paris','cap-position')

# ---------- villes (capitales comprises) ----------
ms=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',raw('List_of_metro_systems'),flags=re.S)
ms=re.sub(r'\{\{(refn|efn|cvt)[^{}]*\}\}','',ms); tb=ms[ms.index('{|',ms.index('==List')):]; tb=tb[:tb.index('\n|}')]
MET=set(); ctry=None
for row in tb.split('\n|-'):
    cells=[l for l in row.split('\n') if l.startswith('|')]
    links=[re.findall(r'\[\[([^]|]+)\|?([^]]*)\]\]',c) for c in cells]
    f=next(((k,m.group(1)) for k,c in enumerate(cells) for m in [re.search(r'\{\{flag[^|]*\|([^}|]+)',c)] if m),None)
    if f and f[0]>0: ctry=f[1]; l=links[f[0]-1]
    else: l=links[1] if len(links)>1 else []
    if l: MET.add((norm(l[0][1] or l[0][0]),ctry))
MN={m for m,_ in MET}
MX={norm(x) for x in ['Séville','Valence (Espagne)','Porto','Francfort','Rennes','Lille','Kiev','Kyiv','Naples','Bruxelles','New Delhi']}
def metro(a,e):
    en=norm(a['en'])
    return norm(e['n']) in MX or any(m==en or (en=='washington' and m=='washingtondc') or (en=='newyork' and m=='newyorkcity') for m in MN) and a['iso'] not in ('VE',) or e['n']=='Caracas'
qa("Une ville qui a un métro",'ville',1,metro,'metro')
qa("Une ville d'Europe qui a un métro",'ville',2,lambda a,e:a['ct']=='Europe' and metro(a,e),'metro')
qa("Une ville d'Asie qui a un métro",'ville',2,lambda a,e:a['ct']=='Asie' and metro(a,e),'metro')
big=lambda a,e,n:a['pop']>=n or (n<=1e7 and e['n']=='Paris')
qa("Une ville de plus de 5 millions d'habitants (banlieue comprise)",'ville',2,lambda a,e:big(a,e,5e6),'ville-pop')
qa("Une ville de plus de 10 millions d'habitants (banlieue comprise)",'ville',2,lambda a,e:big(a,e,1e7),'ville-pop')
for ct,txt in (('Europe',"Une ville d'Europe"),('Asie',"Une ville d'Asie"),('Afrique',"Une ville d'Afrique"),('Amériques',"Une ville d'Amérique")):
    qa(txt,'ville',1,lambda a,e:a['ct']==ct,'ville-continent')
for z,txt,d in (('FR',"Une ville française (outre-mer compris)",1),('US',"Une ville des États-Unis",1),('ES',"Une ville d'Espagne",2),('CN',"Une ville de Chine",2),('JP',"Une ville du Japon",3)):
    qa(txt,'ville',d,lambda a,e:a['z']==z,'ville-pays')
qa("Une ville située dans l'hémisphère sud",'ville',2,lambda a,e:a['co'][1]<0,'ville-position')
qa("Une ville située entre les deux tropiques",'ville',3,lambda a,e:abs(a['co'][1])<23.44,'ville-position')
qa("Une ville qui a accueilli des Jeux olympiques (été ou hiver, jusqu'en 2026)",'ville',2,lambda a,e:e['n'] in ['Athènes','Paris','Londres','Stockholm','Amsterdam','Los Angeles','Berlin','Helsinki','Melbourne','Rome','Tokyo','Mexico','Munich','Montréal','Moscou','Séoul','Barcelone','Atlanta','Sydney','Pékin','Rio de Janeiro','Sapporo','Oslo','Grenoble','Sarajevo','Vancouver','Milan'],'ville-sport')

# ---------- fleuves ----------
def qf(text,d,pred,model='fleuve'): qa(text,'fleuve',d,pred,model)
for c,txt in (('Af',"d'Afrique"),('As',"d'Asie"),('Eu',"d'Europe"),('AN',"d'Amérique du Nord"),('AS',"d'Amérique du Sud")):
    qf("Un fleuve ou une rivière %s"%txt,1 if c in('Eu','Af') else 2,lambda a,e:c in a['ct'],'fleuve-continent')
for t,txt,d in (('FR','qui coule en France',1),('DE','qui coule en Allemagne',2),('RU','qui coule en Russie',2),('CN','qui coule en Chine',2),('US','qui coule aux États-Unis',2)):
    qf("Un fleuve ou une rivière %s"%txt,d,lambda a,e:t in a['tags'],'fleuve-pays')
qf("Un fleuve ou une rivière de plus de 2 000 km",2,lambda a,e:'long' in a['tags'],'fleuve-longueur')
qf("Un fleuve ou une rivière qui traverse une capitale",2,lambda a,e:'cap' in a['tags'])
qf("Un fleuve qui se jette dans la Méditerranée ou dans la mer du Nord",3,lambda a,e:bool(a['tags']&{'med','nord'}))

# ---------- montagnes ----------
def qm(text,d,pred,model): qa(text,'montagne',d,pred,model)
qm("Un volcan",1,lambda a,e:'volc' in a['tags'],'volcan')
qm("Un sommet de plus de 8 000 mètres",2,lambda a,e:a['alt']>8000,'sommet-alt')
qm("Un sommet de plus de 5 000 mètres",2,lambda a,e:a['alt']>5000,'sommet-alt')
qm("Un sommet de l'Himalaya",2,lambda a,e:'himal' in a['tags'],'sommet-massif')
qm("Un sommet des Alpes",2,lambda a,e:'alpes' in a['tags'],'sommet-massif')
for c,txt in (('Eu',"d'Europe"),('As',"d'Asie"),('Af',"d'Afrique"),('AN',"d'Amérique du Nord")):
    qm("Une montagne ou un volcan %s"%txt,2,lambda a,e:c in a['ct'],'sommet-continent')
qm("Une montagne ou un volcan situé (au moins en partie) en France, outre-mer compris",3,lambda a,e:'FR' in a['cs'],'sommet-pays')
qm("Un volcan d'Asie",3,lambda a,e:'volc' in a['tags'] and 'As' in a['ct'],'volcan')

# ---------- îles et mers ----------
for w,txt,d in (('med',"de la mer Méditerranée",1),('atl',"de l'océan Atlantique (Caraïbes comprises ou non)",2),('pac',"de l'océan Pacifique",2),('ind',"de l'océan Indien",2),('car',"de la mer des Caraïbes",2)):
    qa("Une île, un archipel ou un pays insulaire %s"%txt,'ile',d,lambda a,e:w in a['w'] or (w=='atl' and 'car' in a['w']),'ile-mer')
for i,txt,d in (('FR','française',1),('GR','grecque',2),('ES','espagnole',2),('IT',"italienne",2),('ID',"d'Indonésie (au moins en partie)",2),('GB','britannique',2),('JP','japonaise',3)):
    qa("Une île %s"%txt,'ile',d,lambda a,e:i in a['cs'],'ile-pays')
for t,txt,d in (('EU',"qui borde l'Europe",1),('AS',"qui borde l'Asie",2),('AM',"qui borde le continent américain",2),('FR',"qui borde la France métropolitaine",2)):
    qa("Une mer, un océan ou un golfe %s"%txt,'mer',d,lambda a,e:t in a['tags'],'mer-borde')

# ---------- régions et départements ----------
def rk(names): return [norm(n) for n in names]
q("Une région française au bord de la mer (métropole)",'region',1,rk(['Bretagne','Normandie','Hauts-de-France','Pays de la Loire','Nouvelle-Aquitaine','Occitanie',"Provence-Alpes-Côte d'Azur",'Corse']),'region')
q("Une région française qui a une frontière terrestre avec un pays étranger",'region',2,rk(['Hauts-de-France','Grand Est','Bourgogne-Franche-Comté','Auvergne-Rhône-Alpes',"Provence-Alpes-Côte d'Azur",'Occitanie','Nouvelle-Aquitaine','Guyane']),'region')
def qd(text,d,pred,model): qa(text,'departement',d,pred,model)
SEAD=S('06 11 13 14 17 22 27 29 2A 2B 30 33 34 35 40 44 50 56 59 62 64 66 76 80 83 85 971 972 973 974 976')
qd("Un département français bordé par la mer",1,lambda a,e:a['code'] in SEAD,'dep-mer')
qd("Un département français frontalier d'un pays étranger",2,lambda a,e:a['code'] in S('64 65 31 09 66 06 04 05 73 74 01 39 25 90 68 67 57 54 55 08 02 59 973'),'dep-frontiere')
qd("Un département français voisin de la Suisse",2,lambda a,e:a['code'] in S('68 90 25 39 01 74'),'dep-frontiere')
for r,txt,d in (('Auvergne-Rhône-Alpes',"d'Auvergne-Rhône-Alpes",2),('Bourgogne-Franche-Comté',"de Bourgogne-Franche-Comté",3),('Centre-Val de Loire',"du Centre-Val de Loire",3),('Grand Est',"du Grand Est",2),('Île-de-France',"d'Île-de-France",1),('Nouvelle-Aquitaine',"de Nouvelle-Aquitaine",2),('Occitanie',"d'Occitanie",2),("Provence-Alpes-Côte d'Azur","de Provence-Alpes-Côte d'Azur",2)):
    qd("Un département %s"%txt,d,lambda a,e:a['reg']==r,'dep-region')
qd("Un département français de plus d'un million d'habitants",2,lambda a,e:a['pop']>1e6,'dep-pop')
qd("Un département français de moins de 200 000 habitants",3,lambda a,e:a['pop']<2e5,'dep-pop')
qd("Un département dont le nom contient « Haute » ou « Hautes »",1,lambda a,e:'Haute' in e['n'],'dep-nom')
qd("Un département dont le nom contient le mot « Loire »",2,lambda a,e:re.search(r'\bLoire\b',e['n']),'dep-nom')
qd("Un département dont le nom réunit deux noms avec « et »",2,lambda a,e:'-et-' in e['n'],'dep-nom')
qd("Un département dont le numéro va de 01 à 10",3,lambda a,e:a['code'].isdigit() and int(a['code'])<=10,'dep-numero')
for l in 'CM':
    qd("Un département dont le nom commence par la lettre %s"%l,2,lambda a,e:norm(e['n']).startswith(l.lower()),'dep-lettre')

# ---------- sortie et contrôles ----------
out={'dict':[],'q':[]}
for k in keys:
    e=E[k]; d={'n':e['n'],'p':e['p']}
    if e['al']: d['al']=e['al']
    d['c']=ctype(e); out['dict'].append(d)
import collections
models=collections.Counter(x['m'] for x in Q)
for x in Q:
    assert all(0<=i<len(out['dict']) for i in x['a']) and len(set(x['a']))==len(x['a'])
    assert re.match(r'Une? ',x['t']),x['t']
assert max(models.values())<=0.15*len(Q)
assert all(e['p']>0 for e in E.values()),[e['n'] for e in E.values() if not e['p']]
QD={x['t']:x for x in Q}
for x in Q: x.pop('m')
out['q']=Q
os.makedirs('/tmp/w/src/fus',exist_ok=True)
json.dump(out,open('/tmp/w/src/fus/geo.json','w'),ensure_ascii=False,separators=(',',':'))
print('dict',len(out['dict']),dict(collections.Counter(d['c'] for d in out['dict'])))
print('q',len(Q),dict(collections.Counter(x['c'] for x in Q)),'max modele',models.most_common(3))
print('ecartées',SKIP)
