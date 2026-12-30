# decks Animaux : mammifères, oiseaux, grand mélange -> /tmp/w/src/an/decks.json
import sys,json,re,csv,collections;sys.path.insert(0,'/tmp/w/build')
import pyreadr,an_tab
from an_tab import am,pa,ag,em,eb,eu,num,get,rd,W
A='/tmp/w/src/an/';D='/tmp/w/build/data/'
T={o['n']:o for o in json.load(open(A+'tab.json'))}; X=json.load(open(A+'d.json'))
AL={'Physeter catodon':'Physeter macrocephalus','Vicugna pacos':'Lama pacos','Uncia uncia':'Panthera uncia','Canis familiaris':'Canis lupus familiaris'}
av=rd('avonet');av['k']=av.Genus.astype(str)+' '+av.Species.astype(str)
AVA={'Chroicocephalus ridibundus':'Larus ridibundus','Psittacula krameri':'Alexandrinus krameri','Coloeus monedula':'Corvus monedula'}
avm=av.groupby('k')[['Beak.Length_Culmen','Tarsus.Length','Wing.Length','Tail.Length']].mean()
SL={'Acinonyx jubatus':12.1,'Bos taurus':4,'Bradypus variegatus':14.4,'Canis familiaris':10.1,'Capreolus capreolus':3,'Capra hircus':5.3,'Cavia porcellus':9.4,'Chinchilla lanigera':12.5,'Dasypus novemcinctus':17.4,'Didelphis virginiana':18,'Elephas maximus':3.9,'Equus caballus':2.9,'Equus asinus':3.1,'Erinaceus europaeus':10.1,'Felis catus':12.5,'Galago senegalensis':9.8,'Giraffa camelopardalis':1.9,'Halichoerus grypus':6.2,'Loxodonta africana':3.3,'Macaca mulatta':10.1,'Mesocricetus auratus':14.3,'Mus musculus':12.5,'Oryctolagus cuniculus':8.4,'Ovis aries':3.8,'Pan troglodytes':9.7,'Panthera tigris':15.8,'Panthera onca':10.4,'Panthera leo':13.5,'Papio hamadryas':9.4,'Phocoena phocoena':5.6,'Procavia capensis':5.4,'Rattus norvegicus':13,'Saimiri sciureus':9.6,'Tachyglossus aculeatus':8.6,'Tapirus terrestris':4.4,'Tursiops truncatus':5.2,'Vulpes lagopus':12.5,'Vulpes vulpes':9.8,'Sus scrofa':9.1}
ms={float(r['sleep_total']) for r in csv.DictReader(open(A+'msleep.csv'))}; assert all(v in ms for v in SL.values()),[k for k,v in SL.items() if v not in ms]
IU={'Q211005':0,'Q719675':1,'Q278113':2,'Q96377276':3,'Q11394':3,'Q219127':4,'Q239509':5,'Q237350':6}
def trait(n,cl):
    """données d'une espèce absente de tab.json"""
    a=[n]+([AL[n]] if n in AL else [])
    f=lambda d,c:next((v for v in (get(d,k,c) for k in a) if v is not None),None)
    P=lambda c:f(pa,c);Am=lambda c:f(am,c);G=lambda c:f(ag,c)
    o=dict(poids=Am('adult_body_mass_g') or P('AdultBodyMass_g') or G('Adult.weight..g.'),vie=G('Maximum.longevity..yrs.') or Am('maximum_longevity_y') or (P('MaxLongevity_m') or 0)/12,
     long=(P('AdultHeadBodyLen_mm') or 0)/10,gest=P('GestationLen_d') or Am('gestation_d') or (G('Gestation.Incubation..days.') if cl=='mam' else None),
     incub=Am('incubation_d') or (G('Gestation.Incubation..days.') if cl!='mam' else None),portee=Am('litter_or_clutch_size_n') or P('LitterSize') or G('Litter.Clutch.size'),
     nais=P('NeonateBodyMass_g') or Am('birth_or_hatching_weight_g') or G('Birth.weight..g.'),oeuf=Am('egg_mass_g'),matu=P('SexualMaturityAge_d') or Am('female_maturity_d') or G('Female.maturity..days.'),
     sevr=P('WeaningAge_d') or Am('weaning_d') or G('Weaning..days.'),envol=Am('fledging_age_d'),aire=P('GR_Area_km2'),groupe=P('SocialGrpSize') or P('PopulationGrpSize'),terr=P('HomeRange_km2'),ppan=P('LittersPerYear') or G('Litters.Clutches.per.year'))
    return {k:v for k,v in o.items() if v}
FIX={ # valeurs manquantes ou manifestement fausses dans les bases, remplies à la main (valeurs couramment citées) ; None = écartée
 'Enhydra lutris':dict(poids=28000),'Elephas maximus':dict(long=600),'Hippopotamus amphibius':dict(groupe=15),'Crocodylus niloticus':dict(poids=225000),
 'Amblyrhynchus cristatus':dict(vie=None),'Eretmochelys imbricata':dict(vie=None),'Vipera berus':dict(incub=None,gest=100),'Dendroaspis polylepis':dict(poids=1600),
 'Equus caballus':dict(poids=500000,terr=None),'Ovis aries':dict(poids=70000),'Capra hircus':dict(terr=None),'Equus asinus':dict(terr=None),'Bos taurus':dict(terr=None,aire=None),'Felis catus':dict(terr=None),
 'Tragelaphus strepsiceros':dict(terr=None),'Bradypus variegatus':dict(vie=None),'Vicugna pacos':dict(s=60),'Cuculus canorus':dict(ppan=None),'Apteryx australis':dict(queue=None),
}
def load(f):
    L=[]
    for l in open(D+f+'.txt').read().strip().split('\n'):
        p=l.split('|'); n=p[0]
        o=dict(T[n]) if n in T else trait(n,f)
        if n in X: o.update(X[n])
        o.update(n=n,nom=p[1],cl=f)
        o.update(FIX.get(n,{}))
        if f=='oi': o['e']='🐦';o['z']=p[2];o['k']=int(p[3])
        else: o['e']=p[2];o['z']=p[3];o['v']=float(p[4]) if p[4] else None
        o['z']=o['z'].replace('EAFMO','EFAMO')
        if n in SL:o['dodo']=SL[n]
        if o.get('iu') in IU:o['men']=IU[o['iu']]
        k=AVA.get(n,n)
        if k in avm.index:
            r=avm.loc[k]
            for a,b in(('bec','Beak.Length_Culmen'),('patte','Tarsus.Length'),('aile','Wing.Length'),('queue','Tail.Length')):o[a]=num(r[b])
        if n=='Apteryx australis':o['queue']=None
        L.append(o)
    return L
M,O,R=load('mam'),load('oi'),load('rep')
for l in(M,R):
    for i,o in enumerate(sorted(l,key=lambda o:-o['s'])): o['k']=int(i<(95 if l is M else 22))
for l in(M,O,R):
    for o in l:
        if o.get('nais') and o.get('poids'):o['bbr']=o['nais']/o['poids']*100
        if o.get('oeuf') and o.get('poids'):o['oeufr']=o['oeuf']/o['poids']*100
        o['att']=o.get('gest') if o['cl']=='mam' and o['n'] not in('Ornithorhynchus anatinus','Tachyglossus aculeatus') else o.get('incub') or o.get('gest')
        if o.get('ppan') and o.get('portee'):o['pan']=o['ppan']*o['portee']
        o['matua']=o['matu']/365.25 if o.get('matu') else None
        o['cel']=o['s'] if o['n']!='Vicugna pacos' else None
        o['kg']=o['poids']/1000 if o.get('poids') else None
S1='PanTHERIA et Amniote Life-History Database';S2='AnAge et Amniote Life-History Database';S3='AVONET';S4='UICN, via Wikidata'
YR='bases scientifiques, moyennes par espèce'
def cat(id,e,n,t,g,u,key,x,s=S1,asc=0,f=None,z=0,note=None,lab=None,y=YR,scale=1): return dict(id=id,e=e,n=n,t=t,g=g,u=u,key=key,x=x,s=s,asc=asc,f=f,z=z,note=note,lab=lab,y=y,scale=scale)
LAB=['Préoccupation mineure','Quasi menacé','Vulnérable','En danger','En danger critique','Disparu à l’état sauvage','Éteint']
cor,vie,bb,mil='Corps','Vie','Petits','Monde'
C={}
def c(*a,**k): d=cat(*a,**k);C[d['id']]=d
c('poids','⚖️','Le plus lourd','Poids moyen d’un adulte',cor,'kg','kg','Poids moyen d’un adulte, mâles et femelles confondus. Le plus lourd est numéro 1.',f='pd')
c('leger','🪶','Le plus léger','Poids moyen, du plus léger au plus lourd',cor,'kg','kg','Poids moyen d’un adulte, classé à l’envers : le plus léger est numéro 1.',asc=1,f='pd')
c('long','📏','Longueur du corps','De la tête à la base de la queue',cor,'cm','long','Longueur d’un adulte de la tête à la base de la queue. La queue ne compte pas.')
c('envergure','🦅','Envergure','Largeur ailes déployées',cor,'cm','env','Distance d’un bout d’aile à l’autre quand les ailes sont grandes ouvertes.',s='Wikidata',y='moyenne des valeurs publiées')
c('bec','🥢','Le plus long bec','Longueur du bec',cor,'mm','bec','Longueur moyenne du bec, mesurée sur des oiseaux de musée.',s=S3)
c('queue','🎏','La plus longue queue','Longueur des plumes de la queue',cor,'mm','queue','Longueur moyenne des plumes de la queue, mesurée sur des oiseaux de musée. La traîne du paon n’est pas faite de plumes de la queue : elle ne compte pas.',s=S3)
c('patte','🦵','Les plus longues pattes','Longueur du tarse',cor,'mm','patte','Longueur du tarse, la partie visible de la patte entre le pied et l’articulation du haut.',s=S3)
c('vitesse','💨','Vitesse de pointe','Course ou nage, sur une courte distance',cor,'km/h','v','La plus grande vitesse atteinte sur une courte distance, à la course ou à la nage. Le vol n’est pas compté.',s='Valeurs couramment citées, rassemblées par nos soins',y='chiffres approximatifs',note='Les mesures sont rares et varient selon les auteurs : prends ce classement comme un ordre de grandeur.')
c('vie','🎂','Longévité record','Âge maximal connu',vie,'ans','vie','L’âge du plus vieil individu connu, souvent en captivité. Ce n’est pas la durée de vie moyenne.',s=S2)
c('sommeil','😴','Gros dormeur','Heures de sommeil par jour',vie,'heures','dodo','Nombre moyen d’heures de sommeil par jour, mesuré en captivité pour la plupart des espèces.',s='Savage et West, 2007')
c('tardif','🐢','Adulte sur le tard','Âge des premiers petits possibles',vie,'ans','matua','Âge auquel l’animal peut commencer à avoir des petits. Le plus tardif est numéro 1.',f='mt')
c('precoce','🚀','Adulte très tôt','Âge des premiers petits possibles, à l’envers',vie,'ans','matua','Âge auquel l’animal peut commencer à avoir des petits. Le plus précoce est numéro 1.',asc=1,f='mt')
c('gestation','🤰','Durée de gestation','Temps passé dans le ventre de la mère',bb,'jours','gest','Durée entre la fécondation et la naissance. Pour l’ornithorynque et l’échidné, c’est le temps avant la ponte.')
c('attente','🥚','Attente du bébé','Gestation, ou couvaison pour ceux qui pondent',bb,'jours','att','Durée de la gestation, ou de la couvaison des œufs pour les animaux qui pondent.',s=S2)
c('couvaison','🪺','Durée de couvaison','Temps pour que l’œuf éclose',bb,'jours','incub','Nombre de jours pendant lesquels l’œuf est couvé avant d’éclore.',s=S2)
c('portee','👨‍👩‍👧‍👦','Petits par portée','Nombre moyen de petits ou d’œufs',bb,'','portee','Nombre moyen de petits à chaque naissance, ou d’œufs à chaque ponte.',s=S2)
c('paran','🍼','Petits par an','Naissances ou œufs en un an',bb,'par an','pan','Nombre de petits, ou d’œufs, qu’une femelle a en moyenne en un an : taille de la portée multipliée par le nombre de portées.',s=S2,f='fec')
c('bebe','🐣','Le plus gros bébé','Poids à la naissance',bb,'g','nais','Poids moyen d’un petit à la naissance ou à l’éclosion.',f='bb')
c('bebemini','🤏','Bébé minuscule','Poids du petit comparé à celui de l’adulte',bb,'% de l’adulte','bbr','Poids du petit à la naissance en % du poids de l’adulte, classé à l’envers. Le bébé le plus minuscule par rapport à ses parents est numéro 1.',asc=1,f='bb')
c('oeuf','🥚','Le plus gros œuf','Poids moyen de l’œuf',bb,'g','oeuf','Poids moyen d’un œuf.',s=S2,f='oe')
c('oeufgeant','🏋️','Œuf géant pour sa taille','Poids de l’œuf comparé à la mère',bb,'% du poids adulte','oeufr','Poids d’un œuf en % du poids d’un adulte. Un petit oiseau peut donc être premier.',s=S2,f='oe')
c('envol','🛫','Envol le plus tardif','Âge du départ du nid',bb,'jours','envol','Nombre de jours entre l’éclosion et le premier envol ou le départ du nid.',s=S2)
c('sevrage','🥛','Allaitement le plus long','Âge du sevrage',bb,'jours','sevr','Âge auquel le petit arrête de boire le lait de sa mère.')
c('menace','🚨','Le plus menacé','Statut sur la liste rouge de l’UICN',mil,'','men','Statut sur la liste rouge mondiale, de « préoccupation mineure » à « éteint ». Plus l’espèce est proche de disparaître, mieux elle est classée. Beaucoup d’animaux sont à égalité.',s=S4,z=1,lab=LAB,y='dernier statut connu')
c('aire','🗺️','Répandu dans le monde','Surface où on le trouve à l’état sauvage',mil,'km²','aire','Surface de toutes les régions où l’espèce vit à l’état sauvage. Ne concerne que les animaux terrestres.',s='PanTHERIA (carte UICN)',f='ai')
c('rare','📍','Vit dans un mouchoir de poche','Surface habitée, de la plus petite à la plus grande',mil,'km²','aire','Surface des régions où l’espèce vit à l’état sauvage, classée à l’envers : la plus petite est numéro 1.',s='PanTHERIA (carte UICN)',asc=1,f='ai')
c('territoire','🧭','Grand territoire','Surface parcourue par un animal ou un groupe',mil,'km²','terr','Surface que l’animal, ou son groupe, parcourt habituellement pour vivre.')
c('groupe','👥','Vit en bande','Taille moyenne du groupe',mil,'animaux','groupe','Nombre moyen d’animaux qui vivent ensemble.')
c('celebre','⭐','Le plus célèbre','Nombre de Wikipédias qui lui consacrent un article',mil,'langues','cel','Nombre de langues dans lesquelles Wikipédia a un article sur cet animal. C’est notre mesure de la célébrité.',s='Wikidata',y='décembre 2026')
def sg(v): return None if v is None else float(f'{v:.4g}') if v<1000 else int(float(f'{v:.4g}'))
def deck(id,n,e,ver,L,ids,pre,zmap=None):
    L=sorted(L,key=lambda o:-o['s']); cats=[]
    for i in ids:
        d={k:v for k,v in C[i].items() if v not in(None,0) and k not in('key','scale')}; key=C[i]['key']
        d['v']=[sg(o.get(key)) if o.get(key) or key=='men' and o.get(key)==0 else None for o in L]; d.pop('scale',None);cats.append(d)
        s=sorted([(v,o['nom']) for v,o in zip(d['v'],L) if v is not None],reverse=not d.get('asc'))
        print(f"{i:11}{len(s):4}",' '.join(f'{b} {a:g};' for a,b in s[:7]),'…',' '.join(f'{b} {a:g};' for a,b in s[-3:]))
    return dict(id=id,n=n,e=e,ver=ver,items=[[o['q'],o['nom'],o['z'],dict(e=o['e'],la=o['n'],k=o['k'],c=o['cl'])] for o in L],cats=cats,pre=pre),[o for o in L]
def cl(*a): return a
print('MAMMIFÈRES');mi='poids leger long vitesse vie sommeil tardif precoce gestation portee paran bebe bebemini sevrage menace aire rare territoire groupe celebre'.split()
P=lambda id,n,e,c,k:dict(id=id,n=n,e=e,c=c.split(),k=k)
d1=deck('mam','Mammifères','🦁',11,M,mi,[P('m1','Classique','🎯','#7a45d6 #4b2596','poids vitesse vie gestation portee menace long celebre'),P('m2','Records du corps','🏆','#c23a4b #7d1a33','poids long vitesse vie territoire bebe tardif leger'),P('m3','La famille','🍼','#1769d2 #0c3f8c','gestation portee paran bebe bebemini sevrage tardif precoce'),P('m4','Vie sauvage','🌿','#0f8a5f #07543b','menace aire territoire groupe vitesse rare vie celebre')])
print('OISEAUX');oi='poids leger envergure bec queue patte vie tardif precoce couvaison portee paran oeuf oeufgeant envol menace celebre'.split()
d2=deck('oi','Oiseaux','🦅',12,O,oi,[P('o1','Classique','🎯','#7a45d6 #4b2596','poids envergure vie portee oeuf bec menace celebre'),P('o2','De la tête aux pattes','🦩','#c22f7b #7a1650','poids leger envergure bec queue patte oeuf vie'),P('o3','Au nid','🪺','#a06a00 #5f3d00','couvaison portee paran oeuf oeufgeant envol tardif precoce')])
print('MÉLANGE');mx=[o for o in M if o['k']]+[o for o in O if o['k']][:85]+R
d3=deck('mix','Tous les animaux','🐾',13,mx,'poids leger vie vitesse attente portee paran bebe bebemini tardif precoce menace celebre'.split(),[P('x1','Classique','🎯','#7a45d6 #4b2596','poids leger vie attente portee menace tardif celebre'),P('x2','Les petits','🍼','#1769d2 #0c3f8c','attente portee paran bebe bebemini tardif precoce vie')])
json.dump([d1[0],d2[0],d3[0]],open(A+'decks.json','w'),ensure_ascii=False)
seen={};[seen.setdefault(o['q'],dict(q=o['q'],img=o.get('img'),n=o['nom'],la=o['n'])) for o in M+O+R]; json.dump(list(seen.values()),open(A+'imgs.json','w'),ensure_ascii=False)
print(len(seen),'images', [v['n'] for v in seen.values() if not v['img']])
for l in(M,O,R): print([o['nom'] for o in l if not o.get('poids') or not o.get('vie') or not o.get('portee')])
