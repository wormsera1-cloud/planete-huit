# La fusée, univers animaux : dictionnaire élargi -> /tmp/w/src/fus/v2/an.json (relançable ; python3 dico_an.py)
import json,re,sys,collections,unicodedata,random
import pyreadr
A='/tmp/w/src/an/';R='/tmp/w/src/fus/v2/raw/an/'
def rd(f): return open(R+f).read()
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('’',"'").replace('œ','oe')) if not unicodedata.combining(c)).replace('-',' ').replace("'",' ').strip()

base=json.load(open(R+'base.json'))
ann={}
for f in ['ann_mam','ann_av1','ann_av2','ann_av3','ann_rep']:
    for tok in re.split(r'\s(?=\d+:)',rd(f+'.txt').strip()):
        p=tok.strip().split(':',2); i=int(p[0]); assert i not in ann,i
        ann[i]=(p[1],p[2].strip() if len(p)>2 else None)
M_='mammifère'
CL={'Mammalia':'mammifère','Aves':'oiseau','Reptilia':'reptile'}
E=[]
def add(n,c,p,z='',f='',**k):
    e=dict(n=n,c=c,p=p,al=[],z=set(z),f=set(f),g=set(),sci=None,fam=None,ord=None,poids=None,iu=None); e.update(k); E.append(e); return e
def code(s):
    z=''.join(ch for ch in s if ch in 'EFANSO'); f=''.join(ch for ch in s if ch in 'fmvdxqz')
    assert len(z)+len(f)==len(s),s
    return z,f
for x in base:
    if x['i'] not in ann: continue
    c,name=ann[x['i']]; z,f=code(c)
    add(name or x['n'],CL[x['cl']],x['p'],z,f,sci=x['sci'],fam=x['fam'],ord=x['ord'],poids=x['poids'],iu=x['iu'])
    assert E[-1]['n'],x
print('base non retenues',len(base)-len(E))

# ---------- résolutions Wikidata ----------
SCI={};TIT={}
for i in range(0,600,150):
    try:
        for r in json.load(open(R+f'sci{i}.json')): SCI[r['n']]=max(SCI.get(r['n'],0),int(r['s']))
    except FileNotFoundError: pass
for i in range(0,900,150):
    try:
        for r in json.load(open(R+f'tit{i}.json')): TIT[r['t']]=max(TIT.get(r['t'],0),int(r['s']))
    except FileNotFoundError: pass
def pop(sci,name): 
    s=max(SCI.get(sci,0),0) or TIT.get(name,0)
    return s
# animaux des jeux absents de la base
decks=json.load(open(A+'decks.json'));tit=json.load(open(A+'wiki/titles.json'));have={x['q'] for x in base}
DK={'Chien':('EAFNSOfd','Canidae','Carnivora',30000),'Chat domestique':('EAFNSOfd','Felidae','Carnivora',4000),'Cheval':('EAFNSOfd','Equidae','Perissodactyla',500000),
 'Vache':('EAFNSOfd','Bovidae','Artiodactyla',600000),'Mouton':('EAFNSOfd','Bovidae','Artiodactyla',60000),'Chèvre':('EAFNSOfd','Bovidae','Artiodactyla',50000),'Âne':('EAFNSOfd','Equidae','Perissodactyla',200000),
 'Girafe':('F','Giraffidae','Artiodactyla',1000000),'Panthère des neiges':('A','Felidae','Carnivora',40000),'Capybara':('SN','Caviidae','Rodentia',50000),'Cachalot':('EFANSOmqf','Physeteridae','Cetacea',30000000),
 'Alpaga':('SEOd','Camelidae','Artiodactyla',65000),'Roussette géante indienne':('A','Pteropodidae','Chiroptera',1000),'Héron garde-bœufs':('EAFNSOf','Ardeidae','Pelecaniformes',350),
 'Sphénodon':('O','Sphenodontidae','Rhynchocephalia',500),'Iguane vert':('SN','Iguanidae','Squamata',3000),'Tortue de Floride':('NEASf','Emydidae','Testudines',1500)}
for dk in decks:
    for q,n,z,m in dk['items']:
        if q in have: continue
        have.add(q); c,fa,od,w=DK[n]; z2,f=code(c)
        cl={'mam':'mammifère','oi':'oiseau','rep':'reptile'}[m['c']]
        add(n,cl,tit[q][1],z2,f,sci=m['la'],fam=fa,ord=od,poids=w,iu={'Girafe':'Q278113','Panthère des neiges':'Q278113','Cachalot':'Q278113'}.get(n))
XM={'Cochon':('Suidae','Artiodactyla',100000),'Furet':('Mustelidae','Carnivora',1500),'Zébu':('Bovidae','Artiodactyla',500000),'Mulet':('Equidae','Perissodactyla',400000),'Poney':('Equidae','Perissodactyla',250000),
 'Dingo':('Canidae','Carnivora',15000),'Mammouth':('Elephantidae','Proboscidea',6000000),'Poule':('Phasianidae','Galliformes',2500),'Dodo':('Columbidae','Columbiformes',15000),'Oie domestique':('Anatidae','Anseriformes',5000),'Dinde':('Phasianidae','Galliformes',8000)}
for l in rd('extra.txt').split('\n'):
    if l and l[0]!='#':
        cl,sci,n,al,c=l.split('|'); z,f=code(c); fa,od,w=XM[n]
        p=TIT.get(n) or SCI.get(sci,0)
        add(n,'mammifère' if cl=='m' else 'oiseau',p,z,f,sci=sci,fam=fa,ord=od,poids=w,al=[x for x in al.split(',') if x])
try:
    S2={}
    for r in json.load(open(R+'sci2.json')): S2[r['n']]=max(S2.get(r['n'],0),int(r['s']))
except FileNotFoundError: S2={}
for r in json.load(open(R+'sci3.json')): S2[r['n']]=max(S2.get(r['n'],0),int(r['s']))
for l in (rd('extra2.txt')+'\n'+rd('extra3.txt')).split('\n'):
    if l:
        cl,sci,n,al,c,fa,od,w=l.split('|'); z,f=code(c)
        add(n,{'m':M_,'o':'oiseau','r':'reptile'}[cl],max(S2.get(x,0) for x in sci.split('/')) or 20,z,f,sci=sci.split('/')[0],fam=fa,ord=od,poids=float(w),al=[x for x in al.split(',') if x],iu=None)
IU={'Gaur':'Q278113','Pangolin géant':'Q11394','Hippopotame nain':'Q11394','Tortue-boîte':'Q278113','Mouflon de Corse':'Q278113'}
for e in E: e['iu']=IU.get(e['n'],e['iu'])
add('Être humain','mammifère',TIT.get('Être humain',200),'EFANSO','f',sci='Homo sapiens',fam='Hominidae',ord='Primates',poids=65000,al=['homme','humain','femme'])

# ---------- autres classes ----------
for f,cl in [('fish','poisson'),('amph','amphibien'),('bugs','petite bête'),('crus','crustacé'),('moll',None)]:
    for l in rd(f+'.txt').split('\n'):
        if not l or l[0]=='#': continue
        p=l.split('|'); sci,n,al=p[:3]; t=p[3] if len(p)>3 else ''
        c=cl or ('mollusque' if 'M' in t else 'autre animal marin')
        add(n,c,pop(sci,n),f='',sci=sci,al=[x for x in al.split(',') if x],t=set(t))
for e in E: e.setdefault('t',set())

# ---------- variantes ----------
AL='''Chien:chienne,chiot,toutou|Chat domestique:chat,chatte,chaton,matou|Cheval:jument,poulain,étalon|Vache:bœuf,taureau,veau|Mouton:brebis,bélier,agneau|Chèvre:bouc,chevreau|Âne:ânesse,bourricot|Loup gris:loup,louve,loup arctique|Ours blanc:ours polaire|Panthère des neiges:léopard des neiges,once,irbis|Léopard:panthère,panthère noire|Puma:cougar,lion des montagnes,couguar|Renard roux:renard,goupil|Souris grise:souris,souris domestique|Rat brun:rat,surmulot,rat d'égout|Cerf élaphe:cerf,biche,wapiti|Lapin de garenne:lapin,lapin domestique,lapin nain|Lièvre d’Europe:lièvre|Écureuil roux:écureuil|Éléphant de savane:éléphant d’Afrique,éléphant|Gorille de l’Ouest:gorille|Orang-outan de Bornéo:orang-outan,orang-outang|Élan:orignal|Renne:caribou|Ratel:blaireau à miel|Paon bleu:paon|Coq sauvage:coq doré,coq bankiva|Rouge-gorge:rougegorge|Chouette effraie:effraie des clochers,dame blanche|Poule d’eau:gallinule,gallinule poule-d'eau|Perroquet gris du Gabon:gris du Gabon|Bec-en-sabot du Nil:bec-en-sabot|Pigeon biset:pigeon,pigeon voyageur,colombe|Dindon sauvage:dindon sauvage d'Amérique|Faisan de Colchide:faisan|Cigogne blanche:cigogne|Flamant rose:flamant|Perdrix grise:perdrix|Canard colvert:colvert,canard,caneton,cane|Cygne tuberculé:cygne|Grande Aigrette:aigrette blanche|Aigrette garzette:aigrette|Caïman à lunettes:caïman|Alligator d’Amérique:alligator|Dragon de Komodo:varan de Komodo|Tortue caouanne:caouanne|Tortue imbriquée:tortue à écailles|Pogona:agame barbu,dragon barbu|Tortue de Floride:tortue à tempes rouges,tortue d'eau|Grand dauphin:dauphin,dauphin souffleur|Baleine bleue:rorqual bleu|Baleine à bosse:mégaptère|Hyène tachetée:hyène|Zèbre des plaines:zèbre,zèbre de Burchell|Lynx boréal:lynx|Phoque commun:phoque,veau marin|Macaque rhésus:rhésus|Paresseux à trois doigts:paresseux,aï|Paresseux à deux doigts:unau|Saïmiri:singe écureuil|Pie bavarde:pie|Geai des chênes:geai|Moineau domestique:moineau,piaf|Merle noir:merle|Grand Corbeau:grand corbeau|Grand Cormoran:cormoran|Pinson des arbres:pinson|Rossignol philomèle:rossignol|Alouette des champs:alouette|Martinet noir:martinet|Coucou gris:coucou|Caille des blés:caille|Bouvreuil pivoine:bouvreuil|Buse variable:buse|Épervier d’Europe:épervier|Vanneau huppé:vanneau|Huppe fasciée:huppe|Spatule blanche:spatule|Marabout d’Afrique:marabout|Fou de Bassan:fou|Étourneau sansonnet:étourneau,sansonnet|Chardonneret élégant:chardonneret|Pintade de Numidie:pintade|Kiwi austral:kiwi austral brun|Casoar à casque:casoar|Autruche:autruche d'Afrique|Cacatoès à huppe jaune:cacatoès à crête jaune|Perruche ondulée:perruche domestique|Canari:serin des Canaries|Mouette rieuse:mouette commune|Harfang des neiges:chouette des neiges,harfang|Pic épeiche:pivert noir et rouge|Pic vert:pivert|Héron garde-bœufs:pique-bœuf|Gypaète barbu:gypaète|Balbuzard pêcheur:balbuzard,aigle pêcheur|Pygargue à tête blanche:aigle à tête blanche,aigle américain|Messager sagittaire:serpentaire,secrétaire|Toucan toco:toco|Manchot empereur:empereur|Cerf de Virginie:cariacou|Ours noir:baribal|Ours brun:grizzli,grizzly,ourse|Ours malais:ours des cocotiers,ours soleil|Loutre d’Europe:loutre|Putois:putois d'Europe|Belette:belette d'Europe|Martre des pins:martre|Blaireau européen:blaireau|Hérisson:hérisson d'Europe|Taupe d’Europe:taupe|Loir gris:loir|Raton laveur:raton|Coati roux:coati|Porc-épic à crête:porc-épic|Castor d’Europe:castor|Marmotte des Alpes:marmotte|Hamster doré:hamster|Cochon d’Inde:cobaye|Bison d’Amérique:bison|Buffle d’Afrique:buffle|Buffle d’Asie:buffle d'eau,buffle domestique|Gnou bleu:gnou|Grand koudou:koudou|Saïga:antilope saïga|Pronghorn:antilocapre,antilope d'Amérique|Bouquetin des Alpes:bouquetin des Alpes|Bœuf musqué:ovibos|Yack:yak|Vipère aspic:aspic|Couleuvre à collier:couleuvre helvétique|Orvet:serpent de verre|Python royal:python boule|Boa constricteur:boa,boa constrictor|Iguane vert:iguane|Caméléon commun:caméléon|Anaconda vert:anaconda,anaconda géant|Crocodile marin:crocodile de mer,crocodile d'eau salée|Tortue d’Hermann:tortue de jardin|Tortue géante des Galápagos:tortue des Galápagos|Moloch:diable cornu|Sphénodon:tuatara|Maki catta:lémur catta,maki|Vampire commun:vampire,chauve-souris vampire|Pipistrelle commune:pipistrelle|Panda roux:petit panda|Panda géant:panda|Fossa:fosa|Chien viverrin:tanuki|Lycaon:chien sauvage d'Afrique|Daman du Cap:daman|Rat-taupe nu:rat taupe|Échidné:échidné à nez court|Ornithorynque:ornitho|Phacochère:phacochère commun|Sanglier:laie,marcassin|Hippopotame:hippo|Rhinocéros blanc:rhino blanc|Koala:ours koala|Kangourou roux:grand kangourou roux|Opossum de Virginie:opossum,sarigue|Mouflon à manchettes:aoudad|Ouistiti commun:ouistiti à toupets blancs|Macaque berbère:magot,macaque de Gibraltar|Mandrill:mandrill|Gélada:babouin gélada|Chimpanzé:chimpanzé commun|Rorqual commun:fin whale|Orque:épaulard,baleine tueuse|Béluga:baleine blanche,bélouga|Morse:walrus|Léopard de mer:phoque léopard|Éléphant de mer du Sud:éléphant de mer|Otarie de Californie:lion de mer|Dugong:vache marine|Lamantin des Caraïbes:lamantin|Tapir du Brésil:tapir terrestre|Fennec:renard des sables|Chacal doré:chacal|Loup à crinière:loup à crinière|Guépard:guépard|Jaguarondi:yaguarondi|Serval:chat-tigre|Ratel:ratel|Belle-dame:vanesse'''
for e in E:
    e['n']=e['n'].replace("'",'’').replace('Aigle noir (oiseau)','Aigle noir').replace('Kowari (animal)','Kowari')
for n in('Lièvre ibérique',): pass
BY={e['n']:e for e in E}
assert len(BY)==len(E),[n for n,v in collections.Counter(e['n'] for e in E).items() if v>1]
for it in AL.split('|'):
    n,v=it.split(':',1)
    if n in BY: BY[n]['al']+=[x for x in v.split(',') if norm(x)!=norm(n) and x not in BY[n]['al']]
    else: print('alias sans entrée',n)
# noms latins restés comme nom français
for e in E:
    if re.match(r'^(Cnephaeus|Leucopleurus|Alexandromys|Clethrionomys|Globicephala|Grampus|Nemorhaedus|Gazella|Eutamias|Chelonoidis|Cervus|Pekania)',e['n']):
        FIX={'Cnephaeus nilssonii':'Sérotine de Nilsson','Cnephaeus serotinus':'Sérotine commune','Leucopleurus acutus':'Lagénorhynque de l\'Atlantique','Alexandromys oeconomus':'Campagnol nordique','Clethrionomys glareolus':'Campagnol roussâtre','Globicephala':'Globicéphale','Grampus':'Dauphin de Risso','Nemorhaedus baileyi':'Goral rouge de Bailey','Nemorhaedus caudatus':'Goral à longue queue','Nemorhaedus goral':'Goral de l\'Himalaya','Nemorhaedus griseus':'Goral gris de Chine','Gazella dama':'Gazelle dama','Eutamias sibiricus':'Tamia de Sibérie','Chelonoidis nigra':'Tortue géante de Floreana','Cervus schomburgki':'Cerf de Schomburgk','Pekania pennanti':'Pékan'}
        e['n']=FIX.get(e['n'],e['n'])
CASE={'Commun':'commun','Commune':'commune','Tacheté':'tacheté','Pantropical':'pantropical','Cornes':'cornes','Fines':'fines','Radiée':'radiée','Mauresque':'mauresque','Blanchâtre':'blanchâtre','Lent':'lent','Aquatique':'aquatique','Indienne':'indienne','Fossane':'fossane','Marbré':'marbré','Gris':'gris','Géant':'géant','Marsupial':'marsupial','Rayé':'rayé','Australe':'australe','Noir':'noir','Migrateur':'migrateur','Hémachate':'hémachate','Austral':'austral','Roux':'roux'}
for e in E:
    w=e['n'].split(' ')
    e['n']=' '.join([w[0]]+[CASE.get(x,x) for x in w[1:]]).replace('L’Inde','l’Inde').replace('L’Atlantique','l’Atlantique').replace('Lievre Iberique','Lièvre ibérique').replace('Cynopithèque Nègre','Macaque noir à crête')
BY={}
for e in E:
    if e['n'] in BY: print('doublon fusionné',e['n']); continue
    BY[e['n']]=e
E=list(BY.values())

for it in '''Genette commune:genette|Lynx ibérique:lynx pardelle|Marsouin commun:marsouin|Globicéphale commun:globicéphale|Muntjac de Reeves:muntjac|Oryx gazelle:oryx|Éland du Cap:éland|Dik-dik de Kirk:dik-dik|Phalanger blanchâtre:phalanger|Dendrolague de Lumholtz:dendrolague,kangourou arboricole|Lemming des toundras:lemming|Gerbille de Mongolie:gerbille|Tamia de Sibérie:tamia,écureuil de Corée|Chien de prairie à queue noire:chien de prairie|Saki à face blanche:saki|Loris lent:loris|Potto de Bosman:potto|Colobe à épaules blanches:colobe|Cobe onctueux:cobe,waterbuck|Céphalophe de Grimm:céphalophe|Damalisque à front blanc:damalisque|Antilope nilgaut:nilgaut|Cerf sika:sika,cerf de Corse|Cerf élaphe:cerf de Corse|Bouquetin des Alpes:ibex|Fourmilier marsupial rayé:numbat|Grand Bandicoot-lapin:bandicoot,bilby|Chat marsupial moucheté:quoll,dasyure|Ours noir:ours baribal|Glouton:carcajou|Lycaon:chien sauvage|Kangourou roux:kangourou rouge|Fossa:fossa|Verdier d’Europe:verdier|Troglodyte mignon:troglodyte|Sittelle torchepot:sittelle|Harpie féroce:harpie|Choucas des tours:choucas|Chouette effraie:effraie|Chouette hulotte:hulotte|Chevêche d’Athéna:chevêche|Hibou grand-duc:grand-duc|Petit-duc scops:petit-duc|Hibou moyen-duc:moyen-duc|Faucon crécerelle:crécerelle|Linotte mélodieuse:linotte|Serin cini:serin|Mainate religieux:mainate|Cardinal rouge:cardinal|Quetzal resplendissant:quetzal|Ménure superbe:oiseau-lyre,lyre|Martin-chasseur géant:kookaburra,martin-chasseur|Grand Géocoucou:roadrunner,bip-bip|Coq-de-roche péruvien:coq de roche|Urubu noir:urubu|Perroquet youyou:youyou|Conure soleil:conure|Grimpereau des jardins:grimpereau|Martin-pêcheur:martin-pêcheur d’Europe|Nyctale de Tengmalm:chouette de Tengmalm|Pluvier petit-gravelot:petit gravelot|Pluvier grand-gravelot:grand gravelot|Pluvier à collier interrompu:gravelot à collier interrompu|Guignard d’Eurasie:pluvier guignard|Puffin de Scopoli:puffin cendré|Petit Blongios:blongios nain|Corbeau freux:freux|Monticole merle-de-roche:monticole de roche,merle de roche|Corneille noire:corneille|Taïpan du désert:taïpan|Gavial du Gange:gavial|Tarente de Maurétanie:tarente|Requin-taupe commun:requin-taupe|Lieu jaune:lieu|Caille des blés:caille sauvage'''.split('|'):
    n,v=it.split(':',1)
    if n in BY: BY[n]['al']+=[x for x in v.split(',') if norm(x)!=norm(n) and x not in BY[n]['al']]
    else: print('alias sans entrée',n)

# ---------- groupes ----------
FAMG={'Felidae':'felin','Canidae':'canide','Ursidae':'ours','Phocidae':'pinni','Otariidae':'pinni','Odobenidae':'pinni','Cervidae':'cerv','Bovidae':'bovi','Mustelidae':'must','Equidae':'equi',
 'Suidae':'porc','Tayassuidae':'porc','Leporidae':'lago','Viverridae':'viver','Herpestidae':'viver','Eupleridae':'viver','Nandiniidae':'viver','Erinaceidae':'insectivore','Soricidae':'insectivore','Talpidae':'insectivore',
 'Strigidae':'noct_r','Tytonidae':'noct_r','Accipitridae':'diur_r','Falconidae':'diur_r','Pandionidae':'diur_r','Cathartidae':'diur_r','Sagittariidae':'diur_r','Anatidae':'anat','Spheniscidae':'manchot','Columbidae':'pigeon',
 'Trochilidae':'colibri','Picidae':'pic','Corvidae':'corv','Laridae':'larid','Ardeidae':'heron','Paridae':'mesange','Fringillidae':'fring','Alcidae':'alcid','Muscicapidae':'musci','Turdidae':'grive',
 'Varanidae':'lezard','Alligatoridae':'croco','Crocodylidae':'croco','Gavialidae':'croco'}
for e in E:
    fa,od=e['fam'],e['ord']
    if fa in FAMG: e['g'].add(FAMG[fa])
    G=e['g']
    if od in('Cetacea',): G.add('cetace')
    if od=='Primates':
        G.add('primate')
        if fa in('Cercopithecidae','Cebidae','Atelidae','Aotidae','Pitheciidae','Hylobatidae','Hominidae'): G.add('singe')
        if fa in('Lemuridae','Indridae','Cheirogaleidae','Daubentoniidae'): G.add('lemur')
    if od=='Rodentia' or e['n']=='Capybara': G.add('rongeur')
    if od in('Diprotodontia','Dasyuromorphia','Didelphimorphia','Peramelemorphia','Notoryctemorphia','Microbiotheria'): G.add('marsu')
    if od=='Chiroptera': G.add('chiro')
    if od in('Psittaciformes',): G.add('perro')
    if od=='Passeriformes': G.add('passer')
    if od=='Galliformes': G.add('galli')
    if od in('Testudines',) or fa in('Testudinidae','Cheloniidae','Dermochelyidae','Emydidae','Chelidae','Chelydridae','Trionychidae','Carettochelyidae','Dermatemydidae','Platysternidae'): G.add('tortue')
    if fa in('Colubridae','Elapidae','Viperidae','Boidae','Pythonidae','Natricidae'): G.add('serpent')
    if fa in('Agamidae','Anguidae','Chamaeleonidae','Corytophanidae','Eublepharidae','Gekkonidae','Helodermatidae','Iguanidae','Lacertidae','Lanthanotidae','Phyllodactylidae','Varanidae','Dactyloidae','Scincidae'): G.add('lezard')
    if fa in('Ardeidae','Ciconiidae','Threskiornithidae','Phoenicopteridae','Gruidae','Recurvirostridae','Scolopacidae','Balaenicipitidae','Scopidae','Burhinidae','Jacanidae','Aramidae','Charadriidae','Haematopodidae','Ibidorhynchidae','Rostratulidae'): G.add('echass')
    if fa in('Diomedeidae','Procellariidae','Hydrobatidae','Sulidae','Fregatidae','Phaethontidae','Alcidae','Spheniscidae','Stercorariidae'): e['f'].add('m')
    if fa=='Antilocapridae': G|={'antil','cornes'}
    if fa=='Bovidae':
        if not re.search(r'^(Buffle|Bison|Vache|Zébu|Yack|Bœuf|Mouton|Chèvre|Mouflon|Argali|Bouquetin|Markhor|Takin|Tur |Gayal|Banteng|Kouprey|Anoa|Tamarau|Grand bharal|Jharal|Goral|Saro|Serow|Chamois|Isard)',e['n']): G.add('antil')
        G.add('cornes')
    if fa in('Rhinocerotidae','Giraffidae','Cervidae'): G.add('cornes')
    if fa in('Bovidae','Cervidae','Equidae','Suidae','Tayassuidae','Rhinocerotidae','Giraffidae','Camelidae','Hippopotamidae','Tapiridae','Tragulidae','Moschidae','Antilocapridae'): G.add('sabot')
    if e['n'] in('Mammouth',): G.discard('cornes')
MAMB=['Baleine boréale','Baleine franche australe','Baleine de biscaye','Baleine franche du Pacifique Nord','Baleine bleue','Baleine à bosse','Rorqual commun','Rorqual boréal','Baleine grise','Baleine pygmée','Baleinoptère à museau pointu','Cachalot','Cachalot nain','Cachalot pygmé']
for e in E:
    n,G,f=e['n'],e['g'],e['f']
    if n in MAMB or re.match(r'(Baleine|Petit rorqual|Hyperoodon|Mésoplodon)',n): G.add('baleine')
    if re.match(r'(Dauphin|Grand dauphin|Orque|Globicéphale|Lagénorhynque|Tucuxi|Boto|Sténo|Faux-orque|Sousouc|Marsouin|Péponocéphale|Epaulard)',n): G.add('dauphin')

# ---------- régime ----------
EL={}
for fn in('elton_birds','elton_mammals'):
    d=list(pyreadr.read_r(A+fn+'.rda').values())[0]
    for r in d.to_dict('records'): EL.setdefault(f"{r['Genus']} {r['Species']}",r)
SYN={'Panthera uncia':'Uncia uncia','Uncia uncia':'Panthera uncia','Canis familiaris':'Canis lupus familiaris'}
for e in E:
    r=EL.get(e['sci']) or EL.get(SYN.get(e['sci'],''))
    if r is None: continue
    s=lambda *c:sum(float(r['Diet.'+x]) for x in c)
    if s('Vfish')>=40: e['g'].add('poissonnivore')
    if s('Inv')>=50: e['g'].add('insectiv')
    if s('PlantO','Seed','Fruit','Nect')>=90: e['g'].add('vegetal')
    if s('Seed','PlantO')>=50: e['g'].add('graines')
    if s('Fruit','Nect')>=50: e['g'].add('fruits')
    if s('Vend','Vect','Vfish','Vunk','Scav')>=60: e['g'].add('carni')
    if s('Scav')>=20: e['g'].add('charogne')
for e in E:
    if e['c']=='mammifère':
        if e['g']&{'bovi','cerv','equi','lago'} or e['fam'] in('Camelidae','Giraffidae','Rhinocerotidae','Elephantidae','Tapiridae','Phascolarctidae','Bradypodidae','Megalonychidae'): e['g'].add('vegetal'); e['g']-={'carni'}
        if e['g']&{'felin','cetace','pinni'} or e['n'] in('Chien','Loup gris','Dingo','Furet','Diable de Tasmanie','Ours blanc'): e['g'].add('carni')
def mark(names,tag,strict=True):
    for n in names.replace("'",'’').split(';'):
        x=next((e for e in E if e['n']==n),None)
        if x: x['g'].add(tag)
        elif strict: print('absent',tag,n)
mark('Autruche;Autruche de Somalie;Émeu;Nandou d’Amérique;Nandou de Darwin;Casoar à casque;Casoar de Bennett;Casoar unicaronculé;Kiwi austral;Kiwi roa;Kiwi de Mantell;Kiwi d\'Owen;Kiwi d\'Okarito;Kakapo;Dodo;Grand Pingouin;Râle atlantis;Râle wéka;Takahé du Sud;Kagou huppé','nevole')
for e in E:
    if 'manchot' in e['g']: e['g'].add('nevole')
mark('Gymnogène d\'Afrique;Vautour moine;Vautour fauve;Vautour africain;Vautour chaugoun;Vautour chassefiente;Vautour de l\'Himalaya;Vautour indien;Vautour de Rüppell;Vautour à long bec;Vautour charognard;Vautour percnoptère;Vautour royal;Vautour oricou;Vautour à tête blanche;Gypaète barbu;Urubu à tête rouge;Urubu à tête jaune;Grand Urubu;Urubu noir;Condor de Californie;Condor des Andes;Vautour pape;Marabout d’Afrique;Marabout argala;Grand Corbeau;Corneille noire;Milan noir;Milan royal;Pygargue à tête blanche;Aigle royal;Aigle des steppes;Aigle ravisseur;Goéland argenté;Goéland marin;Pétrel géant;Caracara huppé;Buse variable;Kéa;Corneille mantelée','charogne')
mark('Grande Aigrette;Aigrette garzette;Pygargue à tête blanche;Manchot Adélie;Spatule blanche;Héron cendré;Balbuzard pêcheur;Fou de Bassan;Martin-pêcheur;Pélican blanc;Pélican frisé;Grand Cormoran;Macareux moine;Manchot empereur;Gavial du Gange;Loutre d’Europe;Orque;Grand dauphin;Phoque commun;Ours blanc;Otarie de Californie;Ours brun;Léopard de mer;Chat viverrin;Loutre de mer;Loutre géante;Tortue alligator','poissonnivore',False)

# ---------- génériques ----------
SNAP=list(E)
def starts(*w):
    rx=re.compile(r'^(Grand |Grande |Petit |Petite )?('+'|'.join(w)+r')s?\b',re.I)
    return lambda e: bool(rx.match(e['n']))
def G_(*t): return lambda e: bool(e['g']&set(t))
def fam(*t): return lambda e: e['fam'] in t
def inc(f,cl): return lambda e: e['c']==cl and f(e)
M,O,Rp,Po,Am,Pb,Cr,Mo='mammifère','oiseau','reptile','poisson','amphibien','petite bête','crustacé','mollusque'
def tg(x): return lambda e:x in e['t']
BY={e['n']:e for e in E}
GEN=[('Singe',M,G_('singe'),[]),('Baleine',M,G_('baleine'),['baleineau']),('Chauve-souris',M,G_('chiro'),[]),('Antilope',M,G_('antil'),[]),('Gazelle',M,starts('Gazelle'),[]),('Lémurien',M,G_('lemur'),['lémur','maki']),('Gibbon',M,fam('Hylobatidae'),[]),('Babouin',M,starts('Babouin','Chacma'),[]),('Macaque',M,starts('Macaque'),[]),('Ouistiti',M,starts('Ouistiti'),[]),('Tamarin',M,starts('Tamarin','Pinché'),[]),('Kangourou',M,starts('Kangourou'),[]),('Wallaby',M,starts('Wallaby'),[]),('Otarie',M,fam('Otariidae'),[]),('Rhinocéros',M,fam('Rhinocerotidae'),['rhino']),('Tapir',M,fam('Tapiridae'),[]),('Ours',M,fam('Ursidae'),['ourson']),('Mulot',M,starts('Mulot'),[]),('Campagnol',M,starts('Campagnol'),[]),('Mouflon',M,starts('Mouflon'),[]),('Bouquetin',M,starts('Bouquetin'),[]),('Singe-araignée',M,starts('Singe-araignée','Atèle'),['atèle']),('Singe hurleur',M,starts('Hurleur'),['hurleur']),('Pangolin',M,fam('Manidae'),[]),('Tatou',M,fam('Dasypodidae'),[]),('Mangouste',M,fam('Herpestidae'),[]),('Civette',M,starts('Civette','Genette'),[]),('Moufette',M,fam('Mephitidae'),['mouffette','sconse','skunk','putois d\'Amérique']),('Chevrotain',M,fam('Tragulidae'),[]),('Pécari',M,fam('Tayassuidae'),[]),('Rorqual',M,fam('Balaenopteridae'),[]),
 ('Mouette',O,starts('Mouette'),[]),('Goéland',O,starts('Goéland'),['gabian']),('Sterne',O,starts('Sterne'),['hirondelle de mer']),('Pingouin',O,lambda e:e['fam'] in('Alcidae','Spheniscidae'),[]),('Manchot',O,fam('Spheniscidae'),[]),('Hirondelle',O,fam('Hirundinidae'),[]),('Aigle',O,lambda e:e['fam']=='Accipitridae' and re.match(r'(Aigle|Pygargue|Harpie)',e['n']),['aiglon']),('Vautour',O,lambda e:re.match(r'(Vautour|Urubu|Condor|Gypaète)',e['n']),[]),('Faucon',O,fam('Falconidae'),[]),('Chouette',O,G_('noct_r'),[]),('Hibou',O,G_('noct_r'),[]),('Perroquet',O,G_('perro'),[]),('Perruche',O,starts('Perruche','Conure','Calopsitte'),[]),('Cacatoès',O,fam('Cacatuidae'),[]),('Ara',O,starts('Ara'),[]),('Corbeau',O,lambda e:re.match(r'(Grand )?(Corbeau|Corneille|Choucas|Corbin)',e['n']),[]),('Oie',O,lambda e:e['n'].startswith('Oie'),['oison']),('Héron',O,fam('Ardeidae'),[]),('Grue',O,fam('Gruidae'),[]),('Pélican',O,fam('Pelecanidae'),[]),('Albatros',O,fam('Diomedeidae'),[]),('Colibri',O,fam('Trochilidae'),['oiseau-mouche']),('Toucan',O,fam('Ramphastidae'),[]),('Pic',O,fam('Picidae'),['pic-vert noir']),('Mésange',O,fam('Paridae'),[]),('Grive',O,starts('Grive'),[]),('Fauvette',O,starts('Fauvette','Hypolaïs'),[]),('Tourterelle',O,starts('Tourterelle','Tourte'),[]),('Kiwi',O,fam('Apterygidae'),[]),('Milan',O,starts('Milan'),[]),('Busard',O,starts('Busard'),[]),('Condor',O,starts('Condor'),[]),('Pygargue',O,starts('Pygargue'),[]),('Bécassine',O,starts('Bécassine'),[]),('Pluvier',O,starts('Pluvier'),[]),('Bergeronnette',O,starts('Bergeronnette'),['hochequeue']),('Gobemouche',O,starts('Gobemouche'),[]),('Bruant',O,starts('Bruant'),[]),('Grèbe',O,fam('Podicipedidae'),[]),('Plongeon',O,fam('Gaviidae'),['huard']),('Frégate',O,fam('Fregatidae'),[]),('Pétrel',O,starts('Pétrel','Océanite'),[]),('Puffin',O,starts('Puffin'),[]),('Ibis',O,starts('Ibis'),[]),('Calao',O,fam('Bucerotidae','Bucorvidae'),[]),('Inséparable',O,starts('Inséparable'),[]),('Loriquet',O,starts('Lori','Loriquet'),['lori']),('Amazone',O,starts('Amazone'),[]),('Roitelet',O,fam('Regulidae'),[]),('Pouillot',O,starts('Pouillot'),[]),('Paradisier',O,fam('Paradisaeidae'),['oiseau de paradis','oiseau du paradis']),
 ('Serpent',Rp,G_('serpent'),['couleuvre ou vipère']),('Lézard',Rp,G_('lezard'),[]),('Tortue',Rp,G_('tortue'),[]),('Tortue marine',Rp,fam('Cheloniidae','Dermochelyidae'),['tortue de mer']),('Crocodile',Rp,G_('croco'),['croco']),('Vipère',Rp,starts('Vipère','Macrovipera'),[]),('Couleuvre',Rp,starts('Couleuvre','Coronelle'),[]),('Cobra',Rp,starts('Cobra','Naja'),['naja']),('Python',Rp,fam('Pythonidae'),[]),('Gecko',Rp,fam('Gekkonidae','Eublepharidae','Phyllodactylidae'),[]),('Varan',Rp,fam('Varanidae'),[]),('Crotale',Rp,starts('Crotale'),['serpent à sonnette']),('Mamba',Rp,starts('Mamba'),[]),
 ('Requin',Po,tg('R'),[]),('Raie',Po,tg('B'),[]),('Requin-marteau',Po,lambda e:'marteau' in e['n'],[]),
 ('Grenouille',Am,tg('G'),['têtard']),
 ('Araignée',Pb,lambda e:'a' in e['t'] and re.search(r'(Épeire|Tégénaire|Pholque|Argiope|Veuve|Malmignatte|violoniste|Mygale|Lycose|Saltique|Argyronète|banane|Atrax|Thomise)',e['n']),[]),('Papillon',Pb,tg('p'),[]),('Ver',Pb,lambda e:re.match(r'(Ver |Sangsue|Ascaris|Nématode|Planaire)',e['n']),['asticot']),('Chenille',Pb,tg('p'),[]),('Mille-pattes',Pb,lambda e:e['n'] in('Scolopendre','Scutigère','Lithobie','Iule'),['millepatte','myriapode']),
 ('Crabe',Cr,lambda e:re.match(r'(Crabe|Tourteau|Étrille|Araignée de mer)',e['n']),[]),('Crevette',Cr,lambda e:'Crevette' in e['n'] or e['n'].startswith('Gambas'),[]),
 ('Coquillage',Mo,lambda e:'H' in e['t'] and 'G' not in e['t'] or 'H' in e['t'] and 'm' in e['t'],[])]
for w in ['Bison', 'Hamster', 'Buffle', 'Lynx', 'Castor', 'Écureuil', 'Porc-épic', 'Opossum', 'Flamant', 'Lièvre', 'Cigogne', 'Cygne', 'Pigeon', 'Moineau', 'Merle', 'Geai', 'Faisan', 'Perdrix', 'Caille', 'Cormoran', 'Coucou', 'Alouette', 'Pinson', 'Spatule', 'Marabout', 'Aigrette', 'Engoulevent', 'Bécasseau', 'Chevalier', 'Courlis', 'Barge', 'Vanneau', 'Gravelot', 'Guêpier', 'Rollier', 'Loriot', 'Pie-grièche', 'Traquet', 'Rougequeue', 'Pipit', 'Torcol', 'Foulque', 'Râle', 'Bécasse', 'Avocette', 'Échasse', 'Outarde', 'Tétras', 'Lagopède', 'Gélinotte', 'Nandou', 'Macareux', 'Guillemot', 'Labbe', 'Sarcelle', 'Eider', 'Tadorne', 'Fuligule', 'Harle', 'Macreuse', 'Ouette', 'Bernache', 'Butor', 'Jabiru', 'Tantale', 'Touraco', 'Tisserin', 'Bulbul', 'Tragopan', 'Moqueur']:
    c=M if w in {'Lynx', 'Castor', 'Buffle', 'Porc-épic', 'Opossum', 'Écureuil', 'Bison', 'Hamster', 'Lièvre'} else O
    t=starts(w) if w!='Gravelot' else (lambda e:'gravelot' in e['n'])
    if w=='Écureuil': t=lambda e:e['fam']=='Sciuridae' and e['n'].startswith('Écureuil')
    if w=='Pigeon': t=lambda e:e['fam']=='Columbidae' and e['n'].startswith(('Pigeon','Colomb'))
    if w=='Hamster': t=lambda e:'Hamster' in e['n']
    if w=='Marabout': t=starts('Marabout')
    GEN.append((w,c,t,[]))
GEN+=[('Éléphant',M,lambda e:e['fam']=='Elephantidae' and e['n']!='Mammouth',[]),('Cerf',M,fam('Cervidae'),['biche','faon'])]
GEN+=[('Scorpion',Pb,lambda e:e['n'].startswith(('Scorpion','Androctone')),[]),('Mygale',Pb,lambda e:e['n'].startswith(('Mygale','Atrax')),['tarentule']),
 ('Fourmi',Pb,starts('Fourmi'),[]),('Méduse','autre animal marin',lambda e:e['n'].startswith(('Méduse','Pélagie','Rhizostome','Cuboméduse','Cyanée')),[]),
 ('Bongare',Rp,starts('Bongare'),[]),('Mocassin',Rp,starts('Mocassin'),[]),('Taïpan',Rp,starts('Taïpan'),[]),('Vison',M,starts('Vison'),[]),('Fourmilier',M,lambda e:e['fam'] in('Myrmecophagidae','Cyclopedidae'),[])]
# noms qui étaient des variantes d'une espèce et deviennent des entrées propres
for e in E:
    gn={norm(g[0]) for g in GEN}|{norm(a) for g in GEN for a in g[3]}
    e['al']=[a for a in e['al'] if norm(a) not in gn]
GT={'Lémurien':'Lémur','Loriquet':'Lori (oiseau)','Pic':'Picidae','Ara':'Ara (oiseau)','Amazone':'Amazone (oiseau)','Grue':'Grue (oiseau)','Milan':'Milan (oiseau)','Python':'Python (genre)','Kiwi':'Kiwi (oiseau)','Raie':'Raie (poisson)'}
for name,c,test,al in GEN:
    mem=[e for e in SNAP if e['c']==c and test(e) and 'x' not in e['f']]
    assert mem,name
    p=TIT.get(GT.get(name,name)) or TIT.get(name) or max(x['p'] for x in mem)
    g=add(name,c,p,al=list(al),sci=None,t=set());E.pop();g['gen']=len(mem)
    for x in mem: g['z']|=x['z']; g['f']|=x['f']-{'x','d'}; g['t']|=x['t']-{'d','r','e'}
    k=collections.Counter(t for x in mem for t in x['g'])
    g['g']={t for t,v in k.items() if v>=len(mem)*.3}
    for t in ('r','e'):
        if sum(t in x['t'] for x in mem)>=len(mem)*.3: g['t'].add(t)
    w=sorted(x['poids'] for x in mem if x['poids']); g['poids']=w[len(w)//2] if w else None
    if sum(x['iu'] in('Q278113','Q11394','Q96377276','Q219127') for x in mem)>=len(mem)*.5: g['iu']='Q278113'
    g['fam']=None
    dup=next((e for e in E if e['n']==name),None)
    if dup: print('générique déjà présent',name); continue
    E.append(g)
BY={e['n']:e for e in E}
for n,a in [('Pingouin',[]),('Perroquet',[]),('Pic',[])]: pass
for n in('Hibou','Chouette','Perroquet','Perruche','Pic','Grenouille','Ver','Araignée','Tortue','Serpent','Lézard'): assert n in BY
BY['Pingouin']['g']|={'nevole','manchot','alcid'};BY['Pingouin']['z']|=set('EN');BY['Pingouin']['f']|={'m','f','q','z'};BY['Manchot']['g']|={'nevole','manchot'}
BY['Coquillage']['f']|={'m','f'};BY['Chauve-souris']['z']|=set('O');BY['Raie']['t'].add('e');BY['Buffle']['f'].add('d');BY['Éléphant']['f'].add('d');BY['Cerf']['al']+=['wapiti'];BY['Chauve-souris']['f']|={'f'}
for n,t in {'Scorpion':'av','Mygale':'av','Fourmi':'ihvf'}.items(): BY[n]['t']|=set(t)
BY['Méduse']['f']|={'m','v','f'};BY['Requin']['t']-={'y'}
for n in('Râle','Pipit','Pluvier','Barge','Bécasseau','Fuligule','Bernache'): BY[n]['f']-={'m'}
BY['Araignée']['t']|={'a'};BY['Chenille']['t']={'i','f','v','ch'};BY['Ver']['t']={'f'};BY['Ver']['f']=set()

# ---------- étiquettes des classes sans code continent ----------
for e in E:
    if e['c'] not in(M,O,Rp):
        t=e['t']
        for k in 'fmvd':
            if k in t: e['f'].add(k)

for n in('Hurleur du guatemala','Singe-araignée de Geoffroy','Tamandua du Mexique','Quetzal resplendissant','Coyote','Raton laveur','Basilic','Dindon ocellé','Geai vert','Opossum de Virginie'):
    next(e for e in E if e['n']==n)['z'].add('S')
for n,a in {'Vipère péliade':['péliade'],'Cobra indien':['serpent à lunettes','cobra à lunettes'],'Vipère à cornes':['vipère cornue','céraste cornu'],'Agame des colons':['agame'],'Desman des Pyrénées':['desman'],'Fer de lance':['trigonocéphale'],'Almiqui paradoxal':['solénodon'],'Bongare annelé':['bongare rayé']}.items():
    e=next(e for e in E if e['n']==n); e['al']+=[x for x in a if x not in e['al']]

# ---------- unicité ----------
names={norm(e['n']):e for e in E}
assert len(names)==len(E),[n for n,v in collections.Counter(norm(e['n']) for e in E).items() if v>1]
seen={}
for e in sorted(E,key=lambda e:-e['p']):
    al=[]
    for a in e['al']:
        k=norm(a)
        if k==norm(e['n']) or (k in names and names[k]['c']==e['c']) or (k,e['c']) in seen: continue
        seen[k,e['c']]=e['n'];al.append(a)
    e['al']=al
for n,v in json.load(open(R+'pop_fix.json')).items():
    for e in E:
        if e['n']==n and v>e['p']: e['p']=v
for n,v in {'Staphylin':25,'Poisson-coffre':20,'Coquillage':60,'Chenille':60,'Zébu':70}.items():
    for e in E:
        if e['n']==n and e['p']<v: e['p']=v
for n,v in json.load(open(R+'pop_gen.json')).items():
    for e in E:
        if e['n']==n and v>e['p']: e['p']=v
zero=[e['n'] for e in E if not e['p']]; print('sans notoriété',zero)
for e in E:
    if not e['p']: e['p']=5

# ---------- questions ----------
Q=[]
def q(t,c,d,test,extra='',minus=''):
    ex=set(x.replace("'",'’') for x in extra.split(';') if x);mi=set(x.replace("'",'’') for x in minus.split(';') if x)
    for n in ex|mi:
        if n not in BY: print('absent de',t,':',n)
    a=[i for i,e in enumerate(E) if (((c=='animal' or e['c']==c) and test(e)) or e['n'] in ex) and e['n'] not in mi]
    if len(a)<6: print('TROP PEU',t,len(a));return
    a.sort(key=lambda i:(-E[i]['p'],E[i]['n']))
    Q.append(dict(t=t,c=c,d=d,a=a))
has=lambda *t:(lambda e:bool(e['g']&set(t)))
Z=lambda z:(lambda e:bool(e['z']&set(z)) and 'x' not in e['f'])
F=lambda x:(lambda e:x in e['f'])
T=lambda x:(lambda e:x in e['t'])
AND=lambda *p:(lambda e:all(x(e) for x in p))
NOT=lambda p:(lambda e:not p(e))
PUREDOM={'Chien','Chat domestique','Cheval','Poney','Mulet','Âne','Vache','Zébu','Mouton','Chèvre','Cochon','Furet','Alpaga','Lama','Cochon d’Inde','Poule','Dinde','Oie domestique','Être humain','Bardot'}
wild=lambda e:e['n'] not in PUREDOM and 'x' not in e['f']
menace=lambda e:e['iu'] in('Q278113','Q11394','Q96377276','Q219127') and e['n'] not in PUREDOM
def lettre(l):
    return lambda e:any(norm(x).startswith(l.lower()) for x in [e['n']]+e['al'][:0])
def compose(e): return ' ' in e['n'] or '-' in e['n']
def kg(lo=None,hi=None): return lambda e:e['poids'] is not None and (lo is None or e['poids']>=lo*1000) and (hi is None or e['poids']<=hi*1000)

# mammifères
FRM=AND(F('f'),wild)
q('Un mammifère sauvage qui vit en France (terre ou mer)',M,1,FRM,'Chat sauvage;Daim;Mouflon;Chauve-souris')
for z,l,d in(('E','en Europe',1),('F','en Afrique',1),('A','en Asie',1),('N','en Amérique du Nord (ou centrale)',2),('S','en Amérique du Sud (ou centrale)',2),('NS','en Amérique (du Nord ou du Sud)',1),('O','en Océanie',2)):
    q(f'Un mammifère qui vit {l}',M,d,Z(z),'Chien;Chat domestique;Cheval;Vache;Mouton;Chèvre;Cochon;Âne;Être humain'+(';Thylacine' if z=='O' else ''))
q('Un mammifère qui vit dans la mer',M,1,F('m'),'Ours blanc')
q('Un félin',M,1,has('felin'))
q('Un membre de la famille du chien (canidé)',M,2,has('canide'))
q('Un ours (ou un panda)',M,2,has('ours'),'Panda roux')
q('Un primate (singe, lémurien…)',M,1,has('primate'))
q('Un singe',M,1,has('singe'),minus='Être humain')
q('Un lémurien ou un autre primate de Madagascar',M,3,has('lemur'))
q('Un rongeur',M,1,has('rongeur'))
q('Un lapin ou un lièvre',M,3,has('lago'))
q('Un cétacé (baleine, dauphin…)',M,1,has('cetace'),'Baleine')
q('Une baleine ou un grand cétacé',M,2,has('baleine'),'Orque')
q('Un dauphin ou un marsouin (famille comprise)',M,2,has('dauphin'))
q('Un phoque, une otarie ou un morse',M,2,has('pinni'))
q('Un membre de la famille du cerf (cervidé)',M,2,has('cerv'),'Élan;Renne;Daim;Chevreuil')
q('Un mammifère de la famille des vaches, chèvres et antilopes (bovidé)',M,3,has('bovi'),'Antilope;Gazelle;Mouflon;Bouquetin')
q('Une antilope ou une gazelle',M,2,has('antil'))
q('Un membre de la famille du cheval (équidé)',M,2,has('equi'))
q('Un mammifère de la famille du cochon (porc, sanglier, pécari…)',M,3,has('porc'),'Hippopotame;Pécari')
q('Un mammifère de la famille de la belette (loutre, blaireau…)',M,3,has('must'))
q('Une mangouste, une civette, une genette ou un animal proche',M,3,has('viver'))
q('Une chauve-souris',M,3,has('chiro'))
q('Un petit mammifère mangeur d’insectes (hérisson, taupe, musaraigne…)',M,3,has('insectivore'))
q('Un marsupial',M,2,has('marsu'),'Wallaby;Kangourou')
q('Un mammifère qui porte des cornes ou des bois',M,1,has('cornes'),'Antilope;Gazelle;Mouflon;Bouquetin')
q('Un mammifère à sabots',M,1,has('sabot'),'Antilope;Gazelle;Mouflon;Bouquetin',minus='Mammouth')
q('Un mammifère domestiqué par l’homme (ferme, maison, travail)',M,1,F('d'),'Chien;Chat domestique;Buffle d’Asie;Chameau;Dromadaire;Yack;Renne;Lapin de garenne;Éléphant d’Asie;Hamster;Hamster doré;Chinchilla;Lama;Bardot')
q('Un animal de la ferme à quatre pattes',M,2,lambda e:False,'Vache;Cochon;Mouton;Chèvre;Cheval;Âne;Poney;Mulet;Bardot;Lapin de garenne;Chien;Chat domestique;Buffle d’Asie;Zébu;Lama;Alpaga')
q('Un mammifère qui vole ou plane',M,3,has('chiro'),'Galéopithèque volant;Petit polatouche;Grand polatouche;Polatouche de Sibérie;Polatouche du Japon;Acrobate pygmée;Phalanger volant')
q('Un mammifère qui pèse en général plus de 200 kg',M,1,kg(180),'Ours blanc;Lion;Tigre;Ours brun;Zèbre de Grévy;Rorqual;Baleine;Rhinocéros')
q('Un mammifère qui peut peser plus d’une tonne',M,2,kg(750),'Bison d’Amérique;Bison d’Europe;Cheval;Vache;Ours blanc;Buffle d’Asie;Baleine;Rorqual;Rhinocéros')
q('Un mammifère qui pèse en général moins d’un kilo',M,2,kg(None,1.1),'Chauve-souris;Écureuil roux')
q('Un mammifère qui mange presque uniquement des végétaux',M,1,has('vegetal'),'Panda géant;Panda roux;Alpaga;Antilope;Gazelle')
q('Un mammifère qui se nourrit surtout de viande ou de poisson',M,1,has('carni'))
q('Un mammifère qui mange surtout des insectes ou de petites bêtes (vers, krill…)',M,2,has('insectiv','insectivore'),'Pangolin;Tamanoir;Oryctérope;Tatou;Baleine bleue;Chauve-souris')
q('Un mammifère menacé d’extinction (liste rouge)',M,1,menace,'Girafe;Rhinocéros;Gorille de l’Ouest')
q('Un mammifère au nom composé (au moins deux mots)',M,2,compose)
# oiseaux
q('Un oiseau qu’on peut voir à l’état sauvage en France',O,1,AND(F('f'),wild))
for z,l,d in(('E','en Europe',1),('F','en Afrique',1),('A','en Asie',1),('N','en Amérique du Nord (ou centrale)',2),('S','en Amérique du Sud (ou centrale)',2),('NS','en Amérique (du Nord ou du Sud)',1),('O','en Océanie',2)):
    q(f'Un oiseau qui vit {l}',O,d,Z(z),'Poule;Canard colvert'+(';Paon bleu;Dinde' if z=='E' else ''))
q('Un oiseau de mer',O,1,F('m'),'Mouette;Goéland;Sterne;Pélican;Pélican brun;Grand Cormoran;Eider à duvet')
q('Un rapace (de jour ou de nuit)',O,1,has('noct_r','diur_r'),'Aigle;Vautour;Faucon;Milan;Condor;Pygargue;Busard')
q('Un rapace qui chasse le jour (aigle, faucon, vautour…)',O,2,has('diur_r'),'Aigle;Vautour;Faucon;Milan;Condor;Pygargue;Busard')
q('Une chouette ou un hibou',O,1,has('noct_r'))
q('Un perroquet, une perruche ou un cacatoès',O,1,has('perro'))
q('Un oiseau de la famille des canards, des oies et des cygnes',O,2,has('anat'),'Oie')
q('Un échassier (oiseau à longues pattes des marais ou des rivages)',O,2,has('echass'),'Héron;Grue;Ibis')
q('Un héron, une aigrette, une cigogne ou un ibis',O,3,fam('Ardeidae','Ciconiidae','Threskiornithidae'),'Héron;Ibis')
q('Un petit oiseau chanteur ou de jardin (passereau)',O,2,has('passer'),'Hirondelle;Mésange;Grive;Fauvette;Bergeronnette')
q('Un oiseau de la famille du corbeau (pie, geai…)',O,3,has('corv'),'Corbeau')
q('Un pigeon ou une tourterelle',O,3,has('pigeon'),'Tourterelle',minus='Dodo')
q('Un colibri ou un pic',O,3,has('colibri','pic'))
q('Un oiseau de basse-cour ou un gibier à plumes de la famille de la poule',O,2,has('galli'))
q('Un oiseau qu’on élève (basse-cour ou maison)',O,1,F('d'),'Poule;Dinde;Oie;Perroquet;Perruche;Autruche;Pigeon;Cygne;Cygne tuberculé;Mainate religieux;Pigeon biset;Inséparable;Caille;Caille des blés;Caille du Japon;Faisan;Faisan de Colchide;Émeu')
q('Un manchot ou un pingouin (oiseau marin noir et blanc qui plonge)',O,1,has('manchot','alcid'),'Pingouin;Manchot')
q('Un oiseau qui ne vole pas',O,1,has('nevole'),'Kiwi')
q('Un oiseau qui mange surtout du poisson',O,1,has('poissonnivore'),'Héron;Manchot;Pingouin;Pélican;Grand Cormoran;Frégate;Albatros;Sterne;Mouette')
q('Un oiseau qui se nourrit surtout d’insectes ou de petites bêtes',O,2,has('insectiv'),'Hirondelle;Mésange;Pic')
q('Un oiseau qui mange surtout des graines ou des plantes',O,2,has('graines','perro','pigeon'),'Poule;Oie;Canari;Moineau domestique;Verdier d’Europe;Chardonneret élégant')
q('Un oiseau qui mange des charognes',O,3,has('charogne'),'Vautour;Condor;Corbeau')
q('Un oiseau qui pèse moins de 50 g',O,2,kg(None,.055),'Colibri;Roitelet;Mésange;Hirondelle')
q('Un oiseau qui pèse souvent plus de 8 kg',O,3,kg(7.5),'Dindon sauvage;Dinde;Vautour fauve;Vautour moine;Grue blanche')
q('Un oiseau menacé d’extinction (liste rouge)',O,2,menace)
q('Un oiseau au nom composé (au moins deux mots)',O,2,compose)
# reptiles
q('Un reptile qu’on trouve en France métropolitaine (ou sur ses côtes)',Rp,2,F('f'),'Serpent;Lézard;Tortue;Vipère;Couleuvre')
for z,l,d in(('E','en Europe',1),('F','en Afrique',1),('A','en Asie',2),('NS','en Amérique (du Nord ou du Sud)',1),('O','en Océanie',2)):
    q(f'Un reptile qui vit {l}',Rp,d,Z(z))
q('Un serpent',Rp,1,has('serpent'))
q('Un serpent venimeux',Rp,2,AND(has('serpent'),F('v')))
q('Un serpent non venimeux ou constricteur (boa, python, couleuvre…)',Rp,3,AND(has('serpent'),NOT(F('v'))),'Serpent')
q('Un lézard (gecko, iguane, varan…)',Rp,1,has('lezard'))
q('Une tortue',Rp,1,has('tortue'))
q('Un crocodile, un alligator ou un caïman',Rp,2,has('croco'))
q('Un reptile qui vit dans ou près de la mer',Rp,3,F('m'))
q('Un reptile qui peut peser plus de 50 kg',Rp,2,kg(45),'Python réticulé;Alligator d’Amérique;Tortue alligator;Tortue imbriquée;Dragon de Komodo;Anaconda vert;Python molure;Python birman;Crocodile;Tortue marine;Tortue caouanne;Tortue verte;Tortue luth')
q('Un reptile menacé d’extinction (liste rouge)',Rp,2,menace)
q('Un reptile au nom composé (au moins deux mots)',Rp,3,compose)
# poissons
P=Po
q('Un poisson',P,1,lambda e:True)
q('Un requin',P,1,T('R'))
q('Un requin ou une raie',P,2,lambda e:bool(e['t']&{'R','B','C'}),'Poisson-scie')
q('Un poisson de mer',P,1,T('m'),'Requin;Raie')
q('Un poisson d’eau douce (rivière ou lac)',P,1,T('w'),minus='Périophtalme')
q('Un poisson qu’on trouve en France (mer ou rivière)',P,1,T('f'),'Requin;Raie')
q('Un poisson qu’on mange',P,1,T('e'))
q('Un poisson d’aquarium',P,1,T('r'),'Poisson-lune' if False else '')
q('Un poisson plat (ou une raie)',P,2,lambda e:bool(e['t']&{'y','B'}))
q('Un poisson de la Méditerranée',P,3,T('T'),'Requin;Raie;Thon rouge;Sardine;Anchois;Maquereau;Espadon;Saint-pierre;Baudroie;Bar commun;Daurade royale;Mérou;Sole commune;Merlu')
q('Un poisson dangereux (venimeux, électrique ou à grandes dents)',P,2,T('v'),'Grand requin blanc;Requin-tigre;Requin bouledogue;Requin océanique;Requin;Piranha;Barracuda;Anguille électrique;Murène;Fugu;Silure')
q('Un poisson au nom composé (au moins deux mots)',P,2,compose)
# amphibiens
q('Un amphibien',Am,1,lambda e:True)
q('Une grenouille ou un crapaud',Am,1,T('G'))
q('Une salamandre ou un triton',Am,2,T('T'))
q('Un amphibien qu’on trouve en France',Am,2,T('f'),'Grenouille')
# petites bêtes
B=Pb
q('Une petite bête (insecte, araignée, ver…)',B,1,lambda e:True)
q('Un insecte',B,1,T('i'),'Chenille')
q('Un insecte qui vole',B,1,AND(T('i'),T('F')),'Papillon')
q('Un papillon (ou sa chenille)',B,2,T('p'),'Chenille')
q('Un coléoptère (coccinelle, scarabée…)',B,3,T('c'))
q('Une abeille, une guêpe, une fourmi ou un insecte proche',B,2,T('h'))
q('Une araignée, un scorpion ou un autre arachnide',B,2,T('a'),'Araignée')
q('Une petite bête qui pique, mord ou suce le sang',B,2,T('v'),'Guêpe;Araignée;Punaise de lit;Fourmi rousse;Fourmi noire',minus='Papillon')
q('Une petite bête qui n’est pas un insecte',B,2,NOT(T('i')),minus='Chenille')
q('Une petite bête qu’on peut trouver en France',B,1,T('f'),'Papillon;Araignée')
q('Une petite bête qu’on peut trouver dans une maison',B,2,lambda e:False,'Mouche;Moustique;Moustique tigre;Araignée;Tégénaire;Pholque;Fourmi noire;Blatte germanique;Blatte américaine;Mite;Mite alimentaire;Punaise de lit;Puce;Puce du chat;Pou;Acarien;Poisson d’argent;Cloporte;Guêpe;Coccinelle;Punaise verte;Punaise diabolique;Drosophile;Termite;Vrillette;Dermeste;Charançon;Scutigère;Perce-oreille;Grillon domestique;Moucheron' if False else 'Mouche;Moustique;Moustique tigre;Araignée;Tégénaire;Pholque;Fourmi noire;Blatte germanique;Blatte américaine;Mite;Mite alimentaire;Punaise de lit;Puce;Puce du chat;Pou;Acarien;Poisson d’argent;Cloporte;Guêpe;Coccinelle;Punaise verte;Punaise diabolique;Drosophile;Termite;Vrillette;Dermeste;Charançon;Scutigère;Perce-oreille;Grillon domestique')
# crustacés, mollusques
q('Un crustacé',Cr,1,lambda e:True,'Cloporte')
q('Un crustacé qu’on mange',Cr,2,T('e'),'Crabe;Crevette')
q('Un mollusque',Mo,1,lambda e:True)
q('Un coquillage ou un escargot',Mo,2,T('H'),'Coquillage;Escargot de Bourgogne')
q('Une pieuvre, un calmar ou un proche (céphalopode)',Mo,3,T('K'))
q('Un mollusque qu’on mange',Mo,2,T('e'),'Coquillage')
# tous animaux
mer=lambda e:'m' in e['f']
q('Un fruit de mer (coquillage ou crustacé qu’on mange)','animal',1,lambda e:(e['c'] in(Cr,Mo) and 'e' in e['t'] and ('m' in e['t'] or e['c']==Cr) and 'w' not in e['t']),'Coquillage;Crabe;Crevette;Oursin')
q('Un animal qui vit dans la mer','animal',1,mer,'Ours blanc;Crabe;Crevette;Coquillage;Iguane marin;Crocodile marin')
q('Un animal qu’on peut voir à l’état sauvage en France (terre, air ou eau)','animal',1,AND(F('f'),wild))
q('Un animal venimeux ou qui pique','animal',2,F('v'),'Ornithorynque;Crossope aquatique;Loris lent;Loris lent du Bengale;Pitohui bicolore;Serpent;Araignée;Abeille;Bourdon;Guêpe;Frelon;Fourmi de feu;Scorpion languedocien;Méduse aurélie;Crapaud commun;Pieuvre;Oursin;Murène;Scorpion;Méduse;Mygale;Fourmi;Fourmi rousse;Almiqui paradoxal;Musaraigne',minus='Papillon')
q('Un animal élevé par l’homme (ferme, maison, élevage)','animal',1,F('d'),'Chien;Chat domestique;Buffle d’Asie;Chameau;Dromadaire;Yack;Renne;Lapin de garenne;Éléphant d’Asie;Hamster doré;Chinchilla;Poule;Dinde;Oie;Perroquet;Perruche;Autruche;Saumon atlantique;Truite arc-en-ciel;Carpe commune;Poisson rouge;Huître plate;Huître creuse;Moule;Escargot de Bourgogne;Petit-gris;Abeille')
q('Un animal qui vole sans être un oiseau','animal',2,lambda e:(e['c']==B and 'F' in e['t']) or 'chiro' in e['g'],'Papillon;Poisson volant;Galéopithèque volant;Petit polatouche;Grand polatouche;Polatouche de Sibérie;Polatouche du Japon;Acrobate pygmée;Phalanger volant')
q('Un animal à carapace ou à coquille','animal',2,lambda e:'tortue' in e['g'] or e['c']==Cr or e['fam']=='Dasypodidae' or 'H' in e['t'] or 'c' in e['t'],'Tatou;Coquillage;Crabe;Crevette;Cloporte;Nautile;Argonaute;Limule')
q('Un animal qui a six pattes, huit pattes ou plus','animal',3,lambda e:(e['c']==B and bool(e['t']&{'i','a'}) and 'ch' not in e['t']) or e['c']==Cr,'Mille-pattes;Scolopendre;Scutigère;Lithobie;Iule;Cloporte;Tardigrade',minus='Balane;Anatife;Pouce-pied;Chenille')
q('Un animal dont le nom contient un trait d’union','animal',3,lambda e:'-' in e['n'])
for l in 'ABCDFGHLMPRSTV': q(f'Un animal dont le nom commence par la lettre {l}','animal',1,lettre(l))
for l in 'ABCFGHMPRSTV': q(f'Un oiseau dont le nom commence par la lettre {l}',O,2 if l in'BCMPGS' else 3,lettre(l))
for l in 'BCGLMPRSTV': q(f'Un mammifère dont le nom commence par la lettre {l}',M,2 if l in'CLPMG' else 3,lettre(l))
for l in 'BCPRST': q(f'Un poisson dont le nom commence par la lettre {l}',P,3,lettre(l))
for l in 'CPTV': q(f'Un reptile dont le nom commence par la lettre {l}',Rp,3,lettre(l))

assert len({x['t'] for x in Q})==len(Q)
D=[]
for e in E:
    d=dict(n=e['n'],p=e['p'],c=e['c'])
    if e['al']: d['al']=e['al']
    D.append(d)
json.dump(dict(dict=D,q=Q),open('/tmp/w/src/fus/v2/an.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump([dict(n=e['n'],c=e['c'],z=''.join(sorted(e['z'])),f=''.join(sorted(e['f'])),g=sorted(e['g']),sci=e['sci']) for e in E],open(R+'props.json','w'),ensure_ascii=False)
import os
print(len(D),'entrées',collections.Counter(d['c'] for d in D),len(Q),'questions',os.path.getsize('/tmp/w/src/fus/v2/an.json'),'octets')
