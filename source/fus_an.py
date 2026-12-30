# La fusée, univers animaux -> /tmp/w/src/fus/an.json (relançable)
import json,re,sys,random,unicodedata,collections
A_='/tmp/w/src/an/';W=A_+'wiki/'
import pyreadr
decks=json.load(open(A_+'decks.json'))
AN={}
for dk in decks:
    for q,n,z,m in dk['items']: AN.setdefault(q,dict(q=q,n=n,z=set(z),la=m['la'],c=m['c']))
TIT=json.load(open(W+'titles.json'));FULL=json.load(open(W+'full.json'));INTRO=json.load(open(W+'intros.json'))
T={o['n']:o for o in json.load(open(A_+'tab.json'))}
L=sorted(AN.values(),key=lambda a:(a['c'],-TIT[a['q']][1]))
N={a['n']:a for a in L}
def names(s):
    r=s.split(';') if ';' in s else [s]
    out=[x.strip() for x in r if x.strip()]
    for x in out: assert x in N,x
    return set(out)

# ---------- listes par pays ----------
SYN={'Uncia uncia':['Panthera uncia'],'Canis familiaris':['Canis lupus familiaris'],'Physeter catodon':['Physeter macrocephalus'],'Vicugna pacos':['Lama pacos'],
 'Larus ridibundus':['Chroicocephalus ridibundus'],'Ardea alba':['Egretta alba'],'Bubulcus ibis':['Ardea ibis'],'Macropus rufus':['Osphranter rufus'],'Carduelis chloris':['Chloris chloris'],
 'Corvus monedula':['Coloeus monedula'],'Parus caeruleus':['Cyanistes caeruleus'],'Miliaria calandra':[],'Python reticulatus':['Malayopython reticulatus'],'Pteropus giganteus':['Pteropus medius']}
def linkset(files):
    links=set();txt=''
    for f in files:
        t=open(W+'L_List_of_'+f.replace(' ','_')+'.txt').read()
        t=re.sub(r'<ref[^>]*/>|<ref.*?</ref>','',t,flags=re.S);t=re.sub(r'<!--.*?-->','',t,flags=re.S)
        txt+=t
        links|={x.split('#')[0].strip().replace('_',' ').lower() for x in re.findall(r'\[\[([^\]|]+)',t)}
        links|={x.strip().lower() for x in re.findall(r'\[\[[^\]|]+\|([^\]]+)\]\]',t)}
    return links,txt
def inlist(files):
    links,txt=linkset(files);res=set()
    for a in L:
        cands=[a['la']]+SYN.get(a['la'],[])
        t=TIT[a['q']][0]
        if (t and t.lower() in links) or any(c in txt for c in cands) or any(c.lower() in links for c in cands): res.add(a['n'])
    return res
PAYS={'France':['birds of France','mammals of France','reptiles of France'],
 'Grande-Bretagne':['birds of Great Britain','mammals of Great Britain'],
 'Australie':['birds of Australia','monotremes and marsupials of Australia','bats of Australia','rodents of Australia','marine mammals of Australia','placental mammals introduced to Australia','snakes of Australia','lizards of Australia','reptiles of Australia'],
 'Madagascar':['birds of Madagascar','mammals of Madagascar'],'Inde':['birds of India','mammals of India'],'Japon':['birds of Japan','mammals of Japan'],
 'Canada':['birds of Canada','mammals of Canada'],'Brésil':['birds of Brazil','mammals of Brazil'],'Chine':['birds of China','mammals of China']}
if __name__=='__main__' and 'listes' in sys.argv:
    for p,f in PAYS.items():
        r=inlist(f); print('==',p,len(r))
        for c in ('mam','oi','rep'): print(c,';'.join(sorted(n for n in r if N[n]['c']==c)))

# ---------- dictionnaire ----------
CL={'mam':'mammifère','oi':'oiseau','rep':'reptile'}
def norm(s): return ''.join(ch for ch in unicodedata.normalize('NFD',s.lower().replace('’',"'").replace('œ','oe')) if not unicodedata.combining(ch)).replace('-',' ').strip()
ALM={'Chien':'chienne','Chat domestique':'chat','Vache':'bœuf;taureau','Mouton':'brebis;bélier','Chèvre':'bouc','Cheval':'jument','Loup gris':'loup','Ours blanc':'ours polaire','Panthère des neiges':'léopard des neiges;once',
 'Léopard':'panthère','Puma':'cougar;lion des montagnes','Renard roux':'renard','Sanglier':'','Souris grise':'souris','Rat brun':'rat;surmulot','Cerf élaphe':'cerf','Lapin de garenne':'lapin','Lièvre d’Europe':'lièvre','Écureuil roux':'écureuil',
 'Éléphant de savane':'éléphant d’Afrique;éléphant','Gorille de l’Ouest':'gorille','Orang-outan de Bornéo':'orang-outan','Élan':'orignal','Renne':'caribou','Ratel':'blaireau à miel','Paon bleu':'paon','Coq sauvage':'coq doré;coq','Rouge-gorge':'rougegorge',
 'Chouette effraie':'effraie des clochers','Poule d’eau':'gallinule','Manchot empereur':'','Perroquet gris du Gabon':'gris du Gabon;perroquet','Bec-en-sabot du Nil':'bec-en-sabot','Pigeon biset':'pigeon','Dindon sauvage':'dindon;dinde','Faisan de Colchide':'faisan','Cigogne blanche':'cigogne',
 'Flamant rose':'flamant','Perdrix grise':'perdrix','Canard colvert':'colvert;canard','Cygne tuberculé':'cygne','Grande Aigrette':'aigrette','Caïman à lunettes':'caïman','Alligator d’Amérique':'alligator','Dragon de Komodo':'varan de Komodo','Tortue caouanne':'caouanne','Tortue imbriquée':'tortue à écailles','Pogona':'agame barbu;dragon barbu',
 'Tortue de Floride':'tortue à tempes rouges','Grand dauphin':'dauphin','Baleine bleue':'rorqual bleu','Cachalot':'','Hyène tachetée':'hyène','Zèbre des plaines':'zèbre','Lynx boréal':'lynx','Phoque commun':'phoque','Macaque rhésus':'macaque','Paresseux à trois doigts':'paresseux','Saïmiri':'singe écureuil'}
dic=[]
for a in L:
    al=[x for x in ALM.get(a['n'],'').split(';') if x]
    d=dict(n=a['n'],p=TIT[a['q']][1],c=CL[a['c']])
    if al: d['al']=al
    dic.append(d)
seen=collections.Counter(norm(x) for d in dic for x in [d['n']]+d.get('al',[])); assert all(v==1 for v in seen.values()),[k for k,v in seen.items() if v>1]
IDX={d['n']:i for i,d in enumerate(dic)}

# ---------- données du jeu ----------
V={}
for d in decks:
    for c in d['cats']:
        for it,v in zip(d['items'],c['v']):
            if v is not None: V.setdefault(c['id'],{})[AN[it[0]]['n']]=v
V['menace'].update({'Girafe':2,'Tortue géante des Seychelles':2})
def val(k,f,cl=None): return {n for n,v in V[k].items() if f(v) and (cl is None or N[n]['c']==cl)}
def cls(c): return {a['n'] for a in L if a['c']==c}
MAM,OI,REP,ALL=cls('mam'),cls('oi'),cls('rep'),set(N)
def fam(*f): return {a['n'] for a in L if T.get(a['la'],{}).get('fam') in f}
def order(*f): return {a['n'] for a in L if T.get(a['la'],{}).get('ord') in f}
eb=list(pyreadr.read_r(A_+'elton_birds.rda').values())[0];em=list(pyreadr.read_r(A_+'elton_mammals.rda').values())[0]
EL={}
for d in(eb,em):
    d['k']=d.Genus.astype(str)+' '+d.Species.astype(str)
    for r in d.to_dict('records'): EL.setdefault(r['k'],r)
def diet(cols,seuil,cl): return {a['n'] for a in L if a['c']==cl and a['la'] in EL and sum(float(EL[a['la']][c]) for c in cols)>=seuil}

# ---------- zones (celles du jeu, complétées d'après les articles) ----------
Z={a['n']:set(a['z']) for a in L}
for z,s in {'F':'Merle noir;Rouge-gorge;Mésange bleue;Mésange charbonnière;Pinson des arbres;Verdier d’Europe;Chardonneret élégant;Cerf élaphe;Étourneau sansonnet;Pic épeiche;Troglodyte mignon;Sittelle torchepot;Buse variable;Héron cendré;Canard colvert;Loutre d’Europe;Belette;Sterne arctique' ,
 'A':'Mésange bleue;Pinson des arbres;Verdier d’Europe;Chardonneret élégant;Rouge-gorge;Troglodyte mignon;Étourneau sansonnet;Choucas des tours;Chevêche d’Athéna;Chouette effraie;Chat sauvage;Cerf élaphe;Hérisson;Lapin de garenne',
 'O':'Merle noir;Étourneau sansonnet;Moineau domestique;Grive musicienne;Chardonneret élégant;Verdier d’Europe;Alouette des champs;Cygne tuberculé;Canard colvert;Faisan de Colchide;Renard roux;Lapin de garenne;Lièvre d’Europe;Cerf élaphe;Daim;Dindon sauvage',
 'M':'Moineau domestique;Pigeon biset;Étourneau sansonnet;Cygne tuberculé;Daim;Lièvre d’Europe;Faisan de Colchide;Perruche à collier;Tourterelle turque;Sanglier'}.items():
    for n in s.split(';'):
        if n in N: Z[n].add(z)
def zone(l,cl=None): return {n for n in ALL if l in Z[n] and (cl is None or N[n]['c']==cl)}

# ---------- pays : listes Wikipédia (lignes de liste seulement), puis retrait des égarés et ajout des oublis ----------
def inlist2(files):
    txt=''
    for f in files:
        t=open(W+'L_List_of_'+f.replace(' ','_')+'.txt').read()
        t=re.sub(r'<ref[^>]*/>|<ref.*?</ref>','',t,flags=re.S);t=re.sub(r'<!--.*?-->','',t,flags=re.S)
        txt+='\n'.join(l for l in t.split('\n') if l.lstrip().startswith(('*','|')) and not l.lstrip().startswith(('[[File','|image')))+'\n'
    links={x.split('#')[0].strip().replace('_',' ').lower() for x in re.findall(r'\[\[([^\]|]+)',txt)}
    links|={x.strip().lower() for x in re.findall(r'\[\[[^\]|]+\|([^\]]+)\]\]',txt)}
    res=set()
    for a in L:
        t=TIT[a['q']][0]
        if (t and t.lower() in links) or any(c in txt or c.lower() in links for c in [a['la']]+SYN.get(a['la'],[])): res.add(a['n'])
    return res
DOM={'Chien','Chat domestique','Cheval','Vache','Mouton','Chèvre','Âne','Alpaga','Lama','Cochon d’Inde'}
def pays(p,plus='',moins=''):
    r=inlist2(PAYS[p])
    return (r|(names(plus) if plus else set()))-{x for x in moins.split(';') if x}
FR=pays('France','Loup gris;Loutre d’Europe;Hérisson;Cerf sika;Rat musqué;Ragondin;Raton laveur;Vipère aspic;Vipère péliade;Couleuvre à collier;Orvet;Lézard vert;Lézard des murailles;Lézard vivipare;Tortue d’Hermann;Tortue de Floride;Tortue caouanne;Tortue luth',
 'Capybara;Castor du Canada;Albatros hurleur;Frégate superbe;Lynx ibérique;Harfang des neiges;Pélican frisé;Pélican blanc;Faucon gerfaut;Baleine boréale;Béluga')-DOM
GB=pays('Grande-Bretagne','Loutre d’Europe;Orvet;Couleuvre à collier;Vipère péliade;Lézard vivipare;Cygne noir',
 'Bison d’Europe;Loup gris;Bruant ortolan;Cigogne noire;Frégate superbe;Harfang des neiges;Faucon gerfaut;Merle d’Amérique;Moqueur polyglotte;Pélican frisé;Vautour percnoptère;Rollier d’Europe;Guêpier d’Europe;Petit-duc scops;Milan noir')-DOM
AU=pays('Australie','Tortue caouanne;Tortue imbriquée;Moloch;Pogona;Lézard à collerette;Dromadaire;Sanglier;Crocodile marin',
 'Bernache du Canada;Courlis cendré;Huppe fasciée;Rollier d’Europe;Héron cendré;Martinet noir;Mouette rieuse;Flamant rose;Sphénodon;Martin-pêcheur;Oie cendrée;Pinson des arbres')
MG=pays('Madagascar','Crocodile du Nil;Tortue verte;Tortue imbriquée;Tortue caouanne;Tortue luth','Capybara;Oryctérope;Musaraigne étrusque;Albatros hurleur;Guêpier d’Europe;Hirondelle de fenêtre;Loriot d’Europe;Canard colvert')
IN=pays('Inde','Cobra indien;Cobra royal;Python réticulé;Gavial du Gange;Crocodile marin;Gecko léopard;Tortue verte;Tortue luth;Tortue imbriquée;Tortue caouanne','Rhinocéros de Java;Rhinocéros de Sumatra;Jaseur boréal')
JP=pays('Japon','','Capybara;Léopard;Tigre;Loup gris;Lynx boréal')&MAM
CA=pays('Canada','Tortue luth;Tortue de Floride','Capybara;Daim;Chat domestique;Tourte voyageuse;Condor de Californie;Fou à pieds bleus;Flamant des Caraïbes;Aigrette garzette;Bécasse des bois;Coucou gris;Courlis cendré;Cygne chanteur;Faucon crécerelle;Foulque macroule;Héron cendré;Hirondelle de fenêtre;Grue cendrée;Tadorne de Belon;Vanneau huppé;Pigeon ramier;Pinson des arbres;Sarcelle d’hiver')
BR=pays('Brésil','Anaconda vert;Boa constricteur;Iguane vert;Caïman à lunettes;Tortue verte;Tortue luth;Tortue caouanne;Tortue imbriquée',
 'Aigrette garzette;Chardonneret élégant;Coucou gris;Faucon crécerelle;Faucon émerillon;Flamant rose;Geai des chênes;Héron cendré;Manchot royal;Martinet noir;Milan noir;Mouette rieuse;Rouge-gorge;Spatule blanche;Tadorne de Belon;Vanneau huppé;Verdier d’Europe;Émeu;Étourneau sansonnet')
CN=pays('Chine','','Capybara;Rhinocéros de Java;Rhinocéros de Sumatra')&MAM

# ---------- groupes ----------
FELINS=fam('Felidae')|{'Chat domestique','Panthère des neiges'}
CANIDES=fam('Canidae')|{'Chien'}
OURS=fam('Ursidae')
PRIMATES=order('Primates')
RONGEURS=order('Rodentia')|{'Capybara'}
CETACES=names('Baleine bleue;Baleine à bosse;Baleine boréale;Baleine grise;Rorqual commun;Cachalot;Orque;Grand dauphin;Dauphin commun;Marsouin commun;Béluga;Narval')
PINNI=fam('Phocidae','Otariidae','Odobenidae')
CERVIDES=fam('Cervidae')
BOVIDES=fam('Bovidae')|names('Vache;Mouton;Chèvre;Yack')
ANTILOPES=names('Antilope cervicapre;Bongo;Gazelle de Thomson;Gnou bleu;Grand koudou;Impala;Oryx gazelle;Saïga;Springbok;Éland du Cap')
EQUIDES=names('Cheval;Âne;Zèbre des plaines;Zèbre de Grévy')
MARSU=names('Koala;Kangourou roux;Wombat;Quokka;Diable de Tasmanie;Opossum de Virginie')
MUSTEL=fam('Mustelidae')
RHINOS=names('Rhinocéros blanc;Rhinocéros noir;Rhinocéros indien;Rhinocéros de Java;Rhinocéros de Sumatra')
NOCT_R=fam('Strigidae','Tytonidae')
DIURNE_R=fam('Accipitridae','Falconidae','Pandionidae','Cathartidae','Sagittariidae')
RAPACES=NOCT_R|DIURNE_R
PERRO=order('Psittaciformes')
MANCHOTS=fam('Spheniscidae')
ANATIDES=fam('Anatidae')
PASSER=order('Passeriformes')
PIGEONS=fam('Columbidae')
GALLI=order('Galliformes')
ECHASS=names('Flamant rose;Flamant des Caraïbes;Héron cendré;Héron garde-bœufs;Grande Aigrette;Aigrette garzette;Cigogne blanche;Cigogne noire;Marabout d’Afrique;Ibis rouge;Ibis sacré;Spatule blanche;Grue cendrée;Grue du Japon;Grue royale;Bec-en-sabot du Nil;Avocette élégante;Échasse blanche;Courlis cendré;Bécasse des bois;Vanneau huppé')
SERPENTS=names('Vipère péliade;Vipère aspic;Cobra royal;Cobra indien;Mamba noir;Couleuvre à collier;Anaconda vert;Boa constricteur;Python réticulé;Python royal')
LEZARDS=names('Dragon de Komodo;Orvet;Iguane vert;Iguane marin;Lézard vivipare;Lézard vert;Lézard des murailles;Lézard à collerette;Monstre de Gila;Gecko léopard;Moloch;Pogona;Caméléon commun')
TORTUES=names('Tortue verte;Tortue luth;Tortue caouanne;Tortue imbriquée;Tortue d’Hermann;Tortue de Floride;Tortue alligator;Tortue géante des Seychelles;Tortue géante des Galápagos')
MARINS=CETACES|PINNI|names('Dugong;Lamantin des Caraïbes;Loutre de mer;Ours blanc')
def S(s): return names(s)

# ---------- consignes ----------
Q=[]
def q(t,c,d,a):
    pool={'mammifère':MAM,'oiseau':OI,'reptile':REP,'animal':ALL}[c]
    a=a&pool
    lim=int(.62*len(pool))
    assert 6<=len(a)<=lim,(t,len(a),lim)
    Q.append(dict(t=t,c=c,d=d,a=sorted(IDX[n] for n in a)))
# pays
q('Un oiseau qu’on peut voir à l’état sauvage en France','oiseau',1,FR) 
q('Un mammifère sauvage qui vit en France (terre ou mer)','mammifère',1,FR)
q('Un reptile qu’on trouve en France métropolitaine','reptile',2,FR)
q('Un mammifère sauvage qui vit en Grande-Bretagne (terre ou mer)','mammifère',2,GB)
q('Un animal qui vit en Australie','animal',1,AU)
q('Un mammifère qui vit en Australie','mammifère',1,AU)
q('Un oiseau qu’on trouve en Australie','oiseau',2,AU)
q('Un reptile qu’on trouve en Australie ou dans ses eaux','reptile',2,AU)
q('Un animal qu’on trouve à Madagascar ou dans ses eaux','animal',3,MG)
q('Un oiseau qu’on trouve à Madagascar','oiseau',3,MG)
q('Un mammifère sauvage qui vit en Inde','mammifère',2,IN-DOM)
q('Un oiseau qu’on peut voir en Inde','oiseau',3,IN)
q('Un reptile qu’on trouve en Inde','reptile',2,IN)
q('Un mammifère sauvage qui vit au Japon (terre ou mer)','mammifère',3,JP-DOM)
q('Un mammifère sauvage qui vit en Chine','mammifère',2,CN-DOM)
q('Un mammifère sauvage qui vit au Canada (terre ou mer)','mammifère',1,CA-DOM)
q('Un oiseau qu’on peut voir au Canada','oiseau',2,CA)
q('Un animal sauvage qu’on trouve au Canada','animal',1,CA-DOM)
q('Un animal qu’on trouve au Brésil','animal',2,BR-DOM)
q('Un mammifère sauvage qui vit au Brésil','mammifère',2,BR-DOM)
q('Un oiseau qu’on trouve au Brésil','oiseau',3,BR)
# continents
for c,cl,ph in (('mammifère','mam','Un mammifère'),('oiseau','oi','Un oiseau'),('reptile','rep','Un reptile')):
    for z,nz,d in (('E','en Europe',1),('F','en Afrique',1),('A','en Asie',2),('M','en Amérique',1),('O','en Océanie',2)):
        a=zone(z,cl)
        if 6<=len(a)<=int(.62*len(cls(cl))) and not(cl=='mam' and z=='M') : q(f'{ph} qui vit {nz}',c,d,a)
q('Un mammifère qui vit en Amérique (du Nord ou du Sud)','mammifère',1,zone('M','mam'))
q('Un animal qui vit en Afrique','animal',1,zone('F'))
q('Un animal qu’on trouve en Océanie','animal',2,zone('O'))
# milieux
ARCT=S('Ours blanc;Renard polaire;Narval;Béluga;Morse;Renne;Bœuf musqué;Baleine boréale;Harfang des neiges;Sterne arctique;Faucon gerfaut;Lagopède alpin;Phoque commun;Phoque gris;Macareux moine;Guillemot de Troïl;Chouette lapone;Orque;Lièvre variable;Glouton;Hermine;Loup gris;Eider à duvet;Grand Corbeau;Baleine à bosse;Baleine bleue;Rorqual commun;Cachalot;Renard roux;Élan;Petit Pingouin;Ours brun')
q('Un animal qu’on peut rencontrer dans l’Arctique','animal',1,ARCT)
q('Un animal qu’on trouve autour de l’Antarctique','animal',2,S('Manchot empereur;Manchot Adélie;Manchot royal;Léopard de mer;Éléphant de mer du Sud;Orque;Albatros hurleur;Sterne arctique;Baleine bleue;Baleine à bosse;Rorqual commun;Cachalot'))
q('Un mammifère qui vit dans la mer','mammifère',1,MARINS)
q('Un animal qui vit en mer ou en tire sa nourriture','animal',1,MARINS|MANCHOTS|S('Tortue verte;Tortue luth;Tortue caouanne;Tortue imbriquée;Iguane marin;Crocodile marin;Albatros hurleur;Fou de Bassan;Fou à pieds bleus;Frégate superbe;Goéland argenté;Sterne arctique;Macareux moine;Petit Pingouin;Guillemot de Troïl;Eider à duvet;Grand Cormoran;Balbuzard pêcheur;Mouette rieuse'))
q('Un animal qui vit dans le désert','animal',2,S('Fennec;Dromadaire;Chameau;Oryx gazelle;Moloch;Gecko léopard;Monstre de Gila;Autruche;Grand Géocoucou;Pogona;Suricate;Springbok;Hamster doré;Caracal;Hyène rayée;Kangourou roux;Émeu;Âne;Saïga;Lézard à collerette;Perruche ondulée;Chacal doré;Coyote'))
q('Un animal qui vit en montagne','animal',2,S('Bouquetin des Alpes;Chamois;Chèvre des Rocheuses;Yack;Marmotte des Alpes;Vigogne;Lama;Alpaga;Panthère des neiges;Condor des Andes;Gypaète barbu;Aigle royal;Kéa;Ours à lunettes;Lagopède alpin;Chinchilla;Vautour fauve;Vautour moine;Panda géant;Panda roux;Puma;Lièvre variable;Macaque berbère;Colibri géant;Oie à tête barrée;Quetzal resplendissant;Ours brun;Mouton;Chèvre'))
# familles
q('Un félin','mammifère',1,FELINS)
q('Un félin à la robe tachetée','mammifère',2,S('Léopard;Guépard;Jaguar;Serval;Ocelot;Margay;Panthère nébuleuse;Panthère des neiges;Lynx boréal;Lynx ibérique;Lynx roux;Lynx du Canada;Chat domestique'))
q('Un membre de la famille du chien (canidé)','mammifère',2,CANIDES)
q('Un primate (singe, lémurien…)','mammifère',1,PRIMATES)
q('Un rongeur','mammifère',1,RONGEURS)
q('Un cétacé (baleine, dauphin…)','mammifère',1,CETACES)
q('Un membre de la famille du cerf (cervidé)','mammifère',2,CERVIDES)
q('Une antilope ou une gazelle','mammifère',2,ANTILOPES|S('Pronghorn'))
q('Un mammifère de la famille de la belette (loutre, blaireau…)','mammifère',3,MUSTEL)
q('Un marsupial','mammifère',2,MARSU)
q('Un mammifère qui porte des cornes','mammifère',1,BOVIDES|ANTILOPES|RHINOS|S('Pronghorn;Girafe;Okapi'))
q('Un mammifère à sabots','mammifère',1,BOVIDES|ANTILOPES|CERVIDES|EQUIDES|RHINOS|S('Pronghorn;Girafe;Okapi;Sanglier;Phacochère;Hippopotame;Chameau;Dromadaire;Lama;Alpaga;Vigogne;Tapir de Malaisie;Tapir du Brésil'))
q('Un animal à longue trompe, groin ou museau très allongé','animal',3,S('Éléphant de savane;Éléphant d’Asie;Tapir de Malaisie;Tapir du Brésil;Tamanoir;Sanglier;Phacochère;Oryctérope;Échidné;Éléphant de mer du Sud;Saïga;Musaraigne étrusque;Coati roux;Taupe d’Europe;Gavial du Gange;Pangolin javanais;Tatou à neuf bandes'))
q('Un rapace (de jour ou de nuit)','oiseau',1,RAPACES)
q('Un rapace qui chasse le jour (aigle, faucon, vautour…)','oiseau',2,DIURNE_R)
q('Une chouette ou un hibou','oiseau',1,NOCT_R)
q('Un perroquet, une perruche ou un cacatoès','oiseau',1,PERRO)
q('Un oiseau de la famille des canards, des oies et des cygnes','oiseau',2,ANATIDES)
q('Un échassier (oiseau à longues pattes des marais ou des rivages)','oiseau',2,ECHASS)
q('Un petit oiseau chanteur ou de jardin (passereau)','oiseau',2,PASSER)
q('Un oiseau de basse-cour ou un gibier à plumes de la famille de la poule','oiseau',2,GALLI)
q('Un manchot ou un pingouin (oiseau marin noir et blanc qui plonge)','oiseau',1,MANCHOTS|S('Petit Pingouin;Guillemot de Troïl;Macareux moine'))
q('Un serpent','reptile',1,SERPENTS)
q('Un lézard','reptile',1,LEZARDS)
q('Une tortue','reptile',1,TORTUES)
# particularités
q('Un oiseau qui ne vole pas','oiseau',1,MANCHOTS|S('Autruche;Émeu;Nandou d’Amérique;Casoar à casque;Kiwi austral;Kakapo'))
q('Un animal venimeux','animal',2,S('Vipère péliade;Vipère aspic;Cobra royal;Cobra indien;Mamba noir;Monstre de Gila;Ornithorynque;Dragon de Komodo'))
q('Un animal domestiqué par l’homme (ferme, maison, travail)','animal',1,DOM|S('Buffle d’Asie;Chameau;Dromadaire;Yack;Renne;Canari;Pigeon biset;Canard de Barbarie;Pintade de Numidie;Hamster doré;Chinchilla;Calopsitte;Perruche ondulée;Dindon sauvage;Canard colvert;Lapin de garenne;Coq sauvage;Oie cendrée;Éléphant d’Asie;Gecko léopard;Paon bleu;Diamant mandarin;Pogona'))
q('Un animal rayé (bandes visibles sur le pelage ou la peau)','animal',2,S('Tigre;Zèbre des plaines;Zèbre de Grévy;Okapi;Hyène rayée;Bongo;Grand koudou;Chat sauvage;Chat domestique;Panda roux;Blaireau européen;Maki catta;Raton laveur;Cobra royal;Gazelle de Thomson;Springbok;Couleuvre à collier;Éland du Cap;Coati roux;Suricate'))
q('Un animal qui pond des œufs sans être un oiseau','animal',3,(REP-S('Orvet;Lézard vivipare;Vipère péliade;Vipère aspic;Anaconda vert;Boa constricteur'))|S('Ornithorynque;Échidné'))
# poids
q('Un animal qui peut peser plus d’une tonne','animal',1,val('poids',lambda v:v>=800)|S('Vache;Cheval;Bison d’Amérique;Bison d’Europe;Crocodile marin'))
q('Un mammifère qui pèse en général plus de 200 kg','mammifère',1,val('poids',lambda v:v>=190,'mam')|S('Ours blanc;Lion;Tigre;Ours brun'))
q('Un mammifère qui pèse en général moins d’un kilo','mammifère',2,val('poids',lambda v:v<=1.1,'mam'))
q('Un animal qui pèse moins de 100 g','animal',2,val('poids',lambda v:v<=.11))
q('Un oiseau qui pèse moins de 50 g','oiseau',2,val('poids',lambda v:v<=.055,'oi'))
q('Un oiseau qui pèse souvent plus de 8 kg','oiseau',2,val('poids',lambda v:v>=7.8,'oi')|S('Dindon sauvage;Vautour fauve'))
q('Un reptile qui peut peser plus de 50 kg','reptile',2,val('poids',lambda v:v>=45,'rep')|S('Python réticulé;Alligator d’Amérique;Tortue alligator;Tortue imbriquée;Dragon de Komodo;Anaconda vert'))
# longévité
q('Un animal qui peut vivre 50 ans ou plus','animal',1,val('vie',lambda v:v>=49.5)|S('Ara rouge;Cacatoès à huppe jaune;Calao bicorne;Éléphant d’Asie'))
q('Un animal qui peut vivre plus de 70 ans','animal',2,val('vie',lambda v:v>=70)|S('Cacatoès à huppe jaune;Ara rouge;Éléphant d’Asie'))
q('Un oiseau qui peut vivre 30 ans ou plus','oiseau',2,val('vie',lambda v:v>=29.5,'oi')|S('Ara rouge;Cacatoès à huppe jaune'))
q('Un mammifère qui peut vivre 40 ans ou plus','mammifère',2,val('vie',lambda v:v>=39.4,'mam'))
q('Un reptile qui peut vivre 50 ans ou plus','reptile',2,val('vie',lambda v:v>=50,'rep'))
# vitesse (course ou nage)
q('Un mammifère qui peut courir à 60 km/h ou plus','mammifère',1,val('vitesse',lambda v:v>=58,'mam')-CETACES)
q('Un mammifère capable d’atteindre 80 km/h','mammifère',2,val('vitesse',lambda v:v>=80,'mam'))
# envergure
q('Un oiseau dont l’envergure peut atteindre 2 mètres','oiseau',2,val('envergure',lambda v:v>=185)|S('Marabout d’Afrique;Bec-en-sabot du Nil;Grue royale;Outarde kori;Frégate superbe;Aigle des Philippines;Harpie féroce'))
# petits
q('Un oiseau qui pond en général 5 œufs ou plus','oiseau',2,val('portee',lambda v:v>=4.7,'oi'))
q('Un oiseau qui ne pond en général qu’un ou deux œufs','oiseau',3,val('portee',lambda v:v<=2.2,'oi'))
q('Un mammifère qui a souvent 5 petits ou plus par portée','mammifère',2,val('portee',lambda v:v>=4.6,'mam'))
q('Un mammifère qui n’a presque toujours qu’un petit à la fois','mammifère',2,val('portee',lambda v:v<=1.15,'mam'))
q('Un reptile qui a souvent plus de 20 œufs ou petits d’un coup','reptile',2,val('portee',lambda v:v>=19,'rep'))
# menace
q('Un animal menacé d’extinction (liste rouge)','animal',1,val('menace',lambda v:v in(2,3,4,5)))
q('Un mammifère menacé d’extinction','mammifère',1,val('menace',lambda v:v in(2,3,4,5),'mam'))
q('Un oiseau menacé d’extinction','oiseau',2,val('menace',lambda v:v in(2,3,4,5),'oi'))
q('Un reptile menacé d’extinction','reptile',2,val('menace',lambda v:v in(2,3,4,5),'rep'))
q('Un animal en danger ou en danger critique d’extinction','animal',3,val('menace',lambda v:v in(3,4,5)))
q('Un animal en danger critique d’extinction','animal',3,val('menace',lambda v:v in(4,5)))
# régime
q('Un oiseau qui mange surtout du poisson','oiseau',1,diet(['Diet.Vfish'],40,'oi')|S('Grande Aigrette;Aigrette garzette;Pygargue à tête blanche;Manchot Adélie;Spatule blanche'))
q('Un animal qui mange beaucoup de poisson','animal',1,diet(['Diet.Vfish'],40,'oi')|diet(['Diet.Vfish'],40,'mam')|S('Grande Aigrette;Aigrette garzette;Pygargue à tête blanche;Manchot Adélie;Spatule blanche;Orque;Loutre d’Europe;Ours blanc;Gavial du Gange;Tortue alligator;Léopard de mer'))
q('Un oiseau qui se nourrit surtout d’insectes ou de petites bêtes','oiseau',2,diet(['Diet.Inv'],50,'oi')|S('Mésange bleue;Grande Aigrette;Héron garde-bœufs'))
q('Un mammifère qui mange surtout des insectes ou de petites bêtes (vers, krill…)','mammifère',2,diet(['Diet.Inv'],50,'mam'))
q('Un mammifère qui mange presque uniquement des végétaux','mammifère',1,diet(['Diet.PlantO','Diet.Seed','Diet.Fruit','Diet.Nect'],90,'mam')|S('Alpaga'))
q('Un mammifère qui se nourrit surtout de viande ou de poisson','mammifère',1,diet(['Diet.Vend','Diet.Vect','Diet.Vfish','Diet.Vunk','Diet.Scav'],60,'mam')|S('Chien'))
q('Un animal qui mange surtout des fruits','animal',3,diet(['Diet.Fruit','Diet.Nect'],50,'mam')|diet(['Diet.Fruit','Diet.Nect'],50,'oi'))
q('Un oiseau qui mange surtout des graines ou des plantes','oiseau',2,diet(['Diet.Seed','Diet.PlantO'],50,'oi')|PERRO|PIGEONS|S('Verdier d’Europe'))
q('Un oiseau qui mange des charognes','oiseau',3,diet(['Diet.Scav'],20,'oi')|S('Condor des Andes;Condor de Californie;Urubu noir;Vautour pape;Vautour fauve;Vautour moine;Vautour percnoptère;Marabout d’Afrique;Gypaète barbu;Grand Corbeau;Corneille noire;Milan noir;Milan royal;Goéland argenté;Kéa'))
# nuit
def intro_noct(): return {a['n'] for a in L if re.search(r'\bnocturnal\b',INTRO[a['q']],re.I)}
STRICT={a['n'] for a in L if a['c']=='mam' and a['la'] in EL and float(EL[a['la']]['Activity.Nocturnal'])==1 and float(EL[a['la']]['Activity.Diurnal'])==0}
NUIT=(STRICT|intro_noct()&(MAM|REP|OI)|NOCT_R|S('Lion;Léopard;Hippopotame;Hérisson;Kiwi austral;Engoulevent d’Europe;Pipistrelle commune;Vampire commun;Roussette géante indienne;Koala;Kakapo'))
q('Un mammifère surtout actif la nuit','mammifère',1,NUIT)
q('Un animal actif surtout la nuit','animal',1,NUIT)
# lettres
def lettre(c,pool,d,l,art):
    q(f'{art} dont le nom commence par la lettre {l}',c,d,{n for n in pool if norm(n)[0]==l.lower()})
for l in 'CPGM': lettre('animal',ALL,1,l,'Un animal')
for l in 'BCPM': lettre('oiseau',OI,2,l,'Un oiseau')
for l in 'CLP': lettre('mammifère',MAM,2,l,'Un mammifère')

json.dump(dict(dict=dic,q=Q),open('/tmp/w/src/fus/an.json','w'),ensure_ascii=False)
assert len({x['t'] for x in Q})==len(Q)
assert all(0<=i<len(dic) for x in Q for i in x['a'])
print(len(dic),'entrées',len(Q),'consignes ; lettres',sum('lettre' in x['t'] for x in Q))
if 'voir' in sys.argv:
    random.seed(int(sys.argv[2]))
    for x in random.sample(Q,20): print('#',x['t'],len(x['a']),':',';'.join(dic[i]['n'] for i in x['a']))
