# exec'd inside build.py : FAO, USGS, Banque mondiale, sport, etc. (needs pandas: run without -I on trusted dir)
import pandas as pd
WP=S+'wp/'
EN={}
for k,c in ISO.items():
    for n in [c['name']['common'],c['name']['official'],c['cioc'],k,*c['altSpellings'][1:]]: 
        if n and (n not in EN or n==c['name']['common']): EN[n]=k
import glob as _g
for f in ['population','coffee-bean-production','human-development-index','maize-production','happiness-cantril-ladder','average-precipitation-per-year']:
    p=S+'ow/'+f+'.csv'
    if os.path.exists(p):
        for r in csv.DictReader(open(p)):
            k='UNK' if r['code']=='OWID_KOS' else r['code']
            if k in ISO: EN[r['entity']]=k
EN.update({'USA':'USA','Korea Republic':'KOR','Korea DPR':'PRK','IR Iran':'IRN','China PR':'CHN','Türkiye':'TUR','Turkey':'TUR','Turkiye':'TUR','Czech Republic':'CZE','Czechia':'CZE',"Côte d'Ivoire":'CIV','Ivory Coast':'CIV',"Cote d'Ivoire":'CIV','Congo DR':'COD','DR Congo':'COD','Democratic Republic of the Congo':'COD','Democratic Republic of Congo':'COD','Congo':'COG','Republic of the Congo':'COG','Cape Verde':'CPV','Cabo Verde':'CPV','Chinese Taipei':'TWN','Taiwan':'TWN','Kyrgyz Republic':'KGZ','Macedonia':'MKD','North Macedonia':'MKD','St Kitts and Nevis':'KNA','St. Kitts and Nevis':'KNA','St Lucia':'LCA','St. Lucia':'LCA','St Vincent and the Grenadines':'VCT','St. Vincent and the Grenadines':'VCT','The Gambia':'GMB','Gambia':'GMB','Brunei Darussalam':'BRN','Great Britain':'GBR','UK':'GBR','South Korea':'KOR','Korea':'KOR','North Korea':'PRK','United States':'USA','Swaziland':'SWZ','Eswatini':'SWZ','East Timor':'TLS','Timor-Leste':'TLS','São Tomé and Príncipe':'STP','Sao Tome and Principe':'STP','Myanmar':'MMR','Burma':'MMR','Bahamas':'BHS','The Bahamas':'BHS','Palestine':'PSE','State of Palestine':'PSE','Kosovo':'UNK','Vatican City':'VAT','Micronesia':'FSM','Federated States of Micronesia':'FSM','Syria':'SYR','Russia':'RUS','UAE':'ARE','PR China':'CHN',"People's Republic of China":'CHN','Republic of Ireland':'IRL','Georgia (country)':'GEO','Ireland':'IRL','Micronesia (country)':'FSM','ENG':'GBR','SCO':'GBR','WAL':'GBR','NIR':'GBR','England':'GBR','Scotland':'GBR','Wales':'GBR','Northern Ireland':'GBR'})
miss=collections.Counter()
def iso(n):
    n=re.sub(r"\s+"," ",n.replace('’',"'")).strip(); k=EN.get(n)
    if not k: miss[n]+=1
    return k
CA_={c['id']:c for c in CATS}
def og(f,col=None,lo=2015,sum_=False):
    o,y={},{}
    for r in csv.DictReader(open(S+'ow/'+f+'.csv')):
        k='UNK' if r['code']=='OWID_KOS' else r['code']; c=col or [x for x in r if x not in('entity','code','year','owid_region')][0]
        if k in ISO and r[c] and int(r['year'])>=lo:
            if sum_: o[k]=o.get(k,0)+float(r[c]); y[k]=int(r['year'])
            elif int(r['year'])>=y.get(k,0): o[k]=float(r[c]); y[k]=int(r['year'])
    return o,list(y.values())
def wb(i,lo=2018,base=None):
    o,ys=dict(base[0]) if base else {},[]
    for r in json.load(open(S+'wb/'+i+'.json'))[1]:
        k='UNK' if r['countryiso3code']=='XKX' else r['countryiso3code']
        if k in ISO and r['value'] is not None and int(r['date'])>=lo: o[k]=r['value']; ys.append(int(r['date']))
    return o,ys
def rep(id,d,s,**k): CA_[id].update(o={a:b for a,b in d[0].items() if a in ISO},y=yr(d[1]),s=s,**k)
BM='Banque mondiale'
# chiffres plus récents que le Factbook ; il ne reste que pour les pays absents (Taïwan, Vatican…)
for i,c in [('pib','NY.GDP.MKTP.CD'),('pibhab','NY.GDP.PCAP.PP.CD'),('inflation','FP.CPI.TOTL.ZG'),('chomage','SL.UEM.TOTL.ZS'),('exportations','NE.EXP.GNFS.CD'),('importations','NE.IMP.GNFS.CD'),('reserves','FI.RES.TOTL.CD'),('esperance','SP.DYN.LE00.IN'),('internet','IT.NET.USER.ZS'),('foret','AG.LND.FRST.ZS')]:
    rep(i,wb(c,base=(CA_[i]['o'],[])),BM)
# --- FAO
q=pd.read_feather(S+'cat/qcl.feather',columns=['year','item','element','unit','value','country'])
q=q[q.year>=2015]; FAO='FAO'
if1=q[(q.element=='Production')&(q.unit=='tonnes')]; if2=q[(q.element=='Stocks')&(q.unit=='animals')]
def fao(src,*items):
    d=src[src['item'].astype(str).isin(items)]; o={}
    assert len(d),items
    for (c,),x in d.groupby(['country'],observed=True):
        k=EN.get(str(c))
        if k: o[k]=float(x.groupby('year').value.sum().sort_index().tail(3).median())
    return o,[]
ali='Agriculture et saveurs'; ani='Animaux'
Y='médiane des 3 dernières années connues, en général 2022 à 2024'
for i,e,n,t,it in [
 ('cafe','☕','Production de café','Café vert récolté',['Coffee, green']),('cacao','🍫','Production de cacao','Fèves de cacao récoltées',['Cocoa beans']),
 ('raisin','🍇','Raisin','Raisin récolté, vin compris',['Grapes']),
 ('riz','🍚','Riz','Riz récolté',['Rice']),('ble','🌾','Blé','Blé récolté',['Wheat']),('mais','🌽','Maïs','Maïs récolté',['Maize']),
 ('patates','🥔','Pommes de terre','Pommes de terre récoltées',['Potatoes']),('tomates','🍅','Tomates','Tomates récoltées',['Tomatoes']),('oignons','🧅','Oignons','Oignons récoltés',['Onions']),('ail','🧄','Ail','Ail récolté',['Garlic']),
 ('carottes','🥕','Carottes','Carottes et navets récoltés',['Carrots and turnips']),('piments','🌶️','Piments et poivrons','Récolte de piments et poivrons frais',['Chillies and peppers, green (Capsicum spp. and Pimenta spp.)']),('champignons','🍄','Champignons','Champignons et truffes cultivés',['Mushrooms']),('aubergines','🍆','Aubergines','Aubergines récoltées',['Eggplants']),
 ('bananes','🍌','Bananes','Bananes récoltées',['Bananas']),('pommes','🍎','Pommes','Pommes récoltées',['Apples']),('oranges','🍊','Oranges','Oranges récoltées',['Oranges']),('citrons','🍋','Citrons','Citrons et citrons verts récoltés',['Lemons and limes']),
 ('avocats','🥑','Avocats','Avocats récoltés',['Avocados']),('ananas','🍍','Ananas','Ananas récoltés',['Pineapples']),('mangues','🥭','Mangues','Mangues récoltées',['Mangoes']),('fraises','🍓','Fraises','Fraises récoltées',['Strawberries']),('pasteques','🍉','Pastèques','Pastèques récoltées',['Watermelons']),('coco','🥥','Noix de coco','Noix de coco récoltées',['Coconuts']),
 ('olives','🫒','Olives','Olives récoltées',['Olives']),('dattes','🌴','Dattes','Dattes récoltées',['Dates']),('arachides','🥜','Cacahuètes','Arachides récoltées',['Groundnuts']),('soja','🫘','Soja','Soja récolté',['Soybeans']),
 ('canne','🎋','Canne à sucre','Canne à sucre récoltée',['Sugar cane']),('vanille','🌸','Vanille','Vanille brute récoltée',['Vanilla, raw']),('caoutchouc','🛞','Caoutchouc naturel','Caoutchouc naturel récolté',['Natural rubber in primary forms']),
 ('miel','🍯','Miel','Miel produit',['Honey']),('lait','🥛','Lait','Lait produit, tous animaux',['Milk']),('oeufs','🥚','Œufs','Œufs produits',['Eggs']),('laine','🧶','Laine','Laine brute produite',['Wool']),('viande','🥩','Viande','Viande produite, tous animaux',['Meat, total'])]:
    add(i,e,n,t,ali,'tonnes',fao(if1,*it),FAO,z=1,y=Y,note='Le chiffre très élevé de la Centrafrique est celui publié par la FAO.' if i=='cafe' else None)
for i,e,n,it in [('vaches','🐄','Vaches','Cattle'),('moutons','🐑','Moutons','Sheep'),('chevres','🐐','Chèvres','Goats'),('porcs','🐖','Cochons','Swine / pigs'),('poulets','🐔','Poulets','Chickens'),('chevaux','🐎','Chevaux','Horses'),('chameaux','🐫','Chameaux et dromadaires','Camels'),('anes','🫏','Ânes','Asses'),('canards','🦆','Canards','Ducks'),('lapins','🐇','Lapins d’élevage','Rabbits')]:
    add(i,e,n,'Nombre d’animaux élevés',ani,'têtes',fao(if2,it),FAO,z=1,y=Y)
qx=S+'ow/x/'
for i,e,n,t,f in [('vin','🍷','Production de vin','Vin produit','Wine'),('fromage','🧀','Production de fromage','Fromage produit','Cheese'),('huileolive','🫒','Huile d’olive','Huile d’olive produite','Olive oil')]:
    p=qx+f+'.csv'
    if not os.path.exists(p) : print('ABSENT',f);continue
    o,ys={},[]
    rows=[r for r in csv.DictReader(open(p)) if r['code'] in ISO]; col=[x for x in rows[0] if '__production__' in x][0]; assert f.lower().split()[0] in col,(f,col)
    ly=max(int(r['year']) for r in rows if r[col])
    for r in rows:
        if r[col] and int(r['year'])>=ly-2: o[r['code']]=float(r[col]); ys.append(int(r['year']))
    add(i,e,n,t,ali,'tonnes',(o,[ly]),FAO,z=1,f='olive' if f=='Olive oil' else None)
CATS[:] = [c for c in CATS if c['id']!='olives'] if any(c['id']=='huileolive' for c in CATS) else CATS
add('carnivores','🍖','Mangeurs de viande','Viande disponible par habitant et par an',ali,'kg',og('meat-supply-per-person',lo=2020),FAO)
add('poissonm','🍣','Mangeurs de poisson','Poissons et fruits de mer par habitant et par an',ali,'kg',og('fish-and-seafood-consumption-per-capita',lo=2020),FAO)
add('calories','🍽️','Calories par jour','Calories disponibles par habitant et par jour',ali,'kcal',og('daily-per-capita-caloric-supply',lo=2020),FAO)
add('peche','🎣','Pêche','Poissons et fruits de mer pêchés',ani,'tonnes',og('capture-fishery-production',lo=2020),'FAO',z=1)
add('aquaculture','🦐','Élevage de poissons','Poissons, crustacés et algues élevés',ani,'tonnes',og('aquaculture-farmed-fish-production',lo=2020),'FAO',z=1)
add('mammiferes','🦧','Mammifères menacés','Espèces de mammifères menacées',ani,'espèces',wb('EN.MAM.THRD.NO',lo=2015),BM+' (UICN)')
add('oiseaux','🦜','Oiseaux menacés','Espèces d’oiseaux menacées',ani,'espèces',wb('EN.BIR.THRD.NO',lo=2015),BM+' (UICN)')
# --- mines
m=pd.read_feather(S+'cat/minerals.feather'); m=m[m.year>=2021]; mi='Mines et industrie'
def mine(c):
    c=f'production_{c}_tonnes'; o,y={},{}
    for a,b,v in m[['country','year',c]].dropna().sort_values('year').itertuples(index=False):
        k=EN.get(str(a))
        if k: o[k]=float(v); y[k]=int(b)
    return o,list(y.values())
for i,e,n,t,c in [('or','🥇','Or','Or extrait des mines','gold_mine'),('argent','🥈','Argent','Argent extrait des mines','silver_mine'),('cuivre','🟠','Cuivre','Cuivre extrait des mines','copper_mine'),('acier','🏗️','Acier','Acier brut produit','steel_processing__crude'),('aluminium','🥫','Bauxite','Bauxite extraite, minerai de l’aluminium','bauxite_mine'),('phosphate','🧪','Phosphates','Roche phosphatée extraite','phosphate_rock_mine')]:
    add(i,e,n,t,mi,'tonnes',mine(c),'USGS et BGS, via Our World in Data',z=1)
def steelfix(): pass
# --- société, tourisme, défense
def tour():
    o,y={},{}; r19={}
    for r in csv.DictReader(open(S+'ow/international-tourist-trips.csv')):
        k=r['code']; v=r['in_tour_arrivals_trips_total_overnight_vis_tourists']
        if k in ISO and v and int(r['year'])>=2017:
            if r['year']=='2019': r19[k]=float(v)
            if int(r['year'])>=y.get(k,0): o[k]=float(v);y[k]=int(r['year'])
    for k in o:
        if 2020<=y[k]<=2022 and k in r19: o[k]=r19[k];y[k]=2019
    for r in json.load(open(S+'wb/ST.INT.ARVL.json'))[1]:
        k=r['countryiso3code']
        if k in ISO and k not in o and 2017<=int(r['date'])<=2019 and r['value']: o[k]=r['value'];y[k]=int(r['date'])
    o['FRA']=100e6;y['FRA']=2024
    return o,list(y.values())
add('tourisme','✈️','Tourisme','Touristes étrangers accueillis par an','Géographie','touristes',tour(),'ONU Tourisme',note='Valeur de 2019 quand la dernière publiée date des années Covid. France : 100 millions en 2024.')
add('criminalite','🚨','Criminalité','Homicides pour 100 000 habitants',pop,'pour 100 000',og('homicide-rate-unodc','value__category_total__sex_total__age_total__unit_of_measurement_rate_per_100_000_population',lo=2012),'ONUDC')
add('bonheur','😊','Bonheur','Note de satisfaction de vie sur 10',pop,'/10',og('happiness-cantril-ladder',lo=2019),'World Happiness Report')
add('idh','🌟','Développement humain','Indice de développement humain',pop,'',og('human-development-index',lo=2020),'ONU (PNUD)')
add('integrite','🕊️','Pays les moins corrompus','Indice de perception de la corruption',pop,'/100',og('ti-corruption-perception-index',lo=2020),'Transparency International')
add('taille','📏','Taille des hommes','Taille moyenne des hommes nés en 1996',pop,'cm',og('average-height-of-men',lo=1996),'NCD-RisC')
add('travail','⏰','Heures travaillées','Heures de travail par an et par actif',eco,'heures',og('annual-working-hours-per-worker',lo=2017),'Our World in Data')
add('femmes','👩‍⚖️','Femmes au Parlement','Part des femmes à la chambre basse',pop,'%',wb('SG.GEN.PARL.ZS'),BM)
add('budgetmil','🛡️','Budget militaire','Dépenses militaires annuelles',eco,'$',og('military-expenditure-total',lo=2018),'SIPRI','mil',z=1)
add('soldats','💂','Soldats','Effectifs des forces armées',pop,'personnes',wb('MS.MIL.TOTL.P1',lo=2017),BM,z=1)
add('investissements','🤑','Investissements étrangers','Entrées nettes d’investissements directs',eco,'$',wb('BX.KLT.DINV.CD.WD',lo=2021),BM)
add('avion','🧳','Passagers aériens','Passagers des compagnies du pays',tr,'passagers',wb('IS.AIR.PSGR',lo=2018),BM,z=1)
add('conteneurs','🏗','Trafic de conteneurs','Conteneurs passés par les ports',tr,'EVP',wb('IS.SHP.GOOD.TU',lo=2017),BM,z=1)
add('satellites','🛰️','Satellites','Objets lancés dans l’espace depuis 1957',tr,'objets',og('cumulative-number-of-objects-launched-into-outer-space',lo=2000),'ONU (UNOOSA)',z=1)
add('brevets','🧠','Brevets','Brevets déposés par des résidents',tr,'brevets',wb('IP.PAT.RESD',lo=2015),BM+' (OMPI)',z=1)
add('science','🔬','Publications scientifiques','Articles par million d’habitants',tr,'articles',og('scientific-publications-per-million',lo=2018),'Our World in Data')
add('pluie','🌧️','Pluie','Précipitations moyennes par an',geo,'mm',og('average-precipitation-per-year',lo=2023),'ERA5 (Copernicus)','clim')
add('sec','🏜️','Pays le plus sec','Précipitations par an, du plus sec au plus humide',geo,'mm',og('average-precipitation-per-year',lo=2023),'ERA5 (Copernicus)','clim',asc=1)
add('seismes','🌋','Grands séismes','Séismes destructeurs recensés depuis 1900',geo,'séismes',og('significant-earthquakes',lo=1900,sum_=True),'NOAA',z=1)
t=pd.read_feather(S+'cat/temp.feather'); t['y']=pd.to_datetime(t.time).dt.year; t=t[t.y==2025]
T0={EN[str(c)]:float(x) for c,x in t.groupby('country',observed=True).temperature_2m.mean().items() if str(c) in EN}
add('chaud','🥵','Pays le plus chaud','Température moyenne de l’année',geo,'°C',(T0,[2025]),'ERA5 (Copernicus)','temp')
add('froid','🥶','Pays le plus froid','Température moyenne, du plus froid au plus chaud',geo,'°C',(T0,[2025]),'ERA5 (Copernicus)','temp',asc=1)
# --- sport et culture (Wikipédia)
sp='Sport et culture'
def lua(f):
    o={}
    body=open(WP+f).read(); body=body[body.index('data.rankings'):]; body=body[:body.index('\n}')]
    for a,b in re.findall(r'^\s*\{\s*(?:"([^"]+)"|\'(?:[^\']+)\')\s*,\s*(\d+)',body,re.M): pass
    for l in body.split('\n'):
        l=l.strip()
        mm=re.match(r'''\{\s*(["'])(.+?)\1\s*,\s*(\d+)\s*,\s*[^,]+,\s*([\d.]+)''',l)
        if not mm: continue
        n=mm[2].replace("\\'","'"); k=iso(n)
        if k and (k not in o or float(mm[4])>o[k]): o[k]=float(mm[4])
    return o
uk='Le Royaume-Uni prend la place de sa meilleure sélection. Les équipes hors liste de pays ne comptent pas dans les rangs.'
add('football','⚽','Football','Classement FIFA masculin',sp,'points',(lua('fifa_m.txt'),[]),'FIFA',y='novembre 2026',f='foot',note=uk)
add('football_f','👟','Football féminin','Classement FIFA féminin',sp,'points',(lua('fifa_w.txt'),[]),'FIFA',y='décembre 2026',f='foot',note=uk)
add('rugby','🏉','Rugby','Classement World Rugby masculin',sp,'points',(lua('rugby.txt'),[]),'World Rugby',y='2026',z=1,note=uk)
add('basket','🏀','Basket','Classement FIBA masculin',sp,'points',(lua('fiba.txt'),[]),'FIBA',y='septembre 2026',z=1)
ol=open(WP+'oly.txt').read(); su,wi={},{}
for mm in re.finditer(r'<span id="(\w+)">\{\{flag ?IOC\|(\w+)[^\n]*\n([^\n]*)\n([^\n]*)\n',ol):
    k=EN.get(mm[2]); 
    if not k: miss['IOC '+mm[2]]+=1; continue
    def nums(l): return [int(x.replace(',','').strip("' ") or 0) for x in re.findall(r"\|\s*('*[\d,]+'*)(?=\s*(?:\|\||$))",re.sub(r'style="[^"]*"','',l))]
    a,b=nums(mm[3]),nums(mm[4])
    if len(a)==5 and len(b)==5: su[k]=a[4]; wi[k]=b[1]
    else: miss['OLY '+mm[2]+str((a,b))]+=1
add('medailles','🏅','Médailles aux JO d’été','Total des médailles olympiques d’été',sp,'médailles',(su,[]),'CIO, via Wikipédia',y='1896 à 2024',f='jo',z=1,note='Sans les anciens pays comme l’URSS ou la RDA.')
add('or_hiver','⛷️','Or aux JO d’hiver','Médailles d’or olympiques d’hiver',sp,'médailles d’or',(wi,[]),'CIO, via Wikipédia',y='1924 à 2026',f='jo',z=1,note='Sans les anciens pays comme l’URSS ou la RDA.')
def table(f,rx,a=None,b=None):
    x=open(WP+f).read(); x=x[x.index(a) if a else 0:]; x=x[:x.index(b,10)] if b else x; o={}
    for mm in re.finditer(rx,x,re.M):
        k=iso(mm[1])
        if k and k not in o: o[k]=float(mm[2].replace(',',''))
    return o
add('nobel','🏆','Prix Nobel','Lauréats, tous domaines',sp,'lauréats',(table('nobel.txt',r'^\| ?\{\{flag\|([^}|]+)\}\}.*?\[\[#[^|]*\|(\d+)\]\]',"{|class",'|}\n'),[]),'Wikipédia',y='1901 à 2026',z=1)
add('milliardaires','🤵','Milliardaires','Nombre de milliardaires en dollars',eco,'milliardaires',(table('billion.txt',r'^\| *\{\{flag\|([^}|]+)\}\}\s*\|{1,2}[^|]*\|\s*([\d,]+)','{| class','|}\n'),[]),'Forbes, via Wikipédia',y='mars 2026',z=1)
add('passeport','🛂','Passeport le plus fort','Destinations accessibles sans visa',sp,'destinations',(table('passport.txt',r'\{(?:flagcountry|#invoke:flag\|country)\|([^}|]+)[^}]*\}\}.*?\|(\d+)\]\]','===2026 Henley','===2024'),[]),'Henley Passport Index, via Wikipédia',y='2026')
add('langues','🗣️','Langues parlées','Nombre de langues vivantes',sp,'langues',(table('lang.txt',r'^\| *\{\{flag\|([^}|]+)\}\}[^\n]*\n\| *[\d,]+\n\| *[\d,]+\n\| *([\d,]+)'),[]),'Ethnologue, via Wikipédia')
isl=table('islands.txt',r'^\| ?\[\[([^\]|]+)\]\]\n\| *([\d,]+)')
add('iles','🏝','Nombre d’îles','Îles et îlots recensés',geo,'îles',(isl,[]),'Wikipédia',z=1)
add('voitures','🚗','Production de voitures','Véhicules fabriqués par an',mi,'véhicules',(table('cars.txt',r'^\| *\{\{flag\|([^}|]+)\}\} *\n\| *([\d,]+)','{|','|}\n'),[]),'OICA, via Wikipédia',y='2025',z=1)
print('noms ignorés:',dict(miss))
tn_=collections.Counter()
for r,n_,c_,p_ in json.load(open(S+'tn/final.json')): tn_[c_]+=p_
add('tennis','🎾','Tennis masculin','Points ATP cumulés des joueurs du top 200',sp,'points',(dict(tn_),[]),'ATP, calcul maison',y='28 décembre 2026',z=1,note='On additionne les points ATP de tous les joueurs du pays classés dans les 200 premiers : le nombre compte, et les meilleurs pèsent beaucoup plus.')
