def norm(s): return ' '.join(re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s.lower().replace('ø','o').replace('đ','d').replace('ł','l').replace('ß','ss').replace('æ','ae')).encode('ascii','ignore').decode()).split())
def cap(s): return s[:1].upper()+s[1:]
def latin(s): return all(ord(c)<0x250 or c in '’‘–' for c in s)
def loadr(p):
    o=[]
    for f in sorted(glob.glob(RAW+p)): o+=json.load(open(f))
    return o
D=[];Q=[]
def add(c,n,p,al=(),**k):
    e=dict(n=n,p=int(p),c=c,al=[a for a in al if a],**k);D.append(e);return e
def cons(t,c,pred,d,mini=6,maxf=.9):
    a=[x for x in D if x['c']==c and pred(x)]
    n=sum(x['c']==c for x in D)
    if len(a)<mini or len(a)>maxf*n: print('  REJET',len(a),'/',n,t);return
    Q.append(dict(t=t,c=c,d=d,a=a))
# ================= FOOTBALL
sel=json.load(open(RAW+'f_sel2.json'))
FRK='psg om ol mon ase bor nan lil ren nic len tfc mtp str aux soc met'.split()
member=collections.defaultdict(set)
for k in list(json.load(open(RAW+'sq_qid.json')))+list(json.load(open(RAW+'sq2_qid.json'))):
    for r in loadr(f'sq_{k}.json'): member[r['p']].add(k)
# infobox de l'ancien générateur : clubs et sélections des joueurs célèbres (bouche les trous Wikidata)
MAP={'bor':'bor','val':'val','new':'new','lil':'lil','nan':'nan'}
oldf={x['qid']:x for x in g['D'] if x['c']=='footballeur'}
att=collections.defaultdict(lambda:collections.defaultdict(set))
for r in loadr('f_att_*.json'): att[r['p']][r['k']].add(r['v'])
for q,x in oldf.items():
    member[q]|=x['cl']
occ={r['p'] for r in loadr('f_occ_*.json')}
NATN={}
QK={}
for f in ('sq_qid.json','sq2_qid.json'):
    for k,v in json.load(open(RAW+f)).items(): QK[v]=k
for f in glob.glob('/tmp/w/src/fus/cache_sp/p54_*.json'):
    k=f.split('p54_')[1][:-5]
    for r in json.load(open(f))['results']['bindings']: member[r['p']['value'].rsplit('/',1)[-1]].add(k)
for r in loadr('f_p54_*.json'):
    if r['c'] in QK: member[r['p']].add(QK[r['c']])
C2=json.load(open('/tmp/w/src/countries.json'))
for c in C2: NATN[c['name']['common']]=c['cca2']
NATN.update({'England':'ENG','Scotland':'SCT','Wales':'WLS','Northern Ireland':'NIR','Republic of Ireland':'IE','Ireland':'IE','West Germany':'DE','Germany':'DE','Soviet Union':'SU','Czechoslovakia':'CS','Yugoslavia':'YU','Ivory Coast':'CI','DR Congo':'CD','Democratic Republic of the Congo':'CD','Congo':'CG','Czech Republic':'CZ','Czechia':'CZ','United States':'US',"United States men's":'US','Cape Verde':'CV','South Korea':'KR','Turkey':'TR','Serbia and Montenegro':'CS2','FR Yugoslavia':'YU'})
NT={}
for r in loadr('natteams2.json')+loadr('natteams.json'):
    m=re.match(r"^(.+?)(?: men's)? national (?:association )?(?:football|soccer) team$",r.get('en',''))
    if not m: continue
    c=m[1]
    if re.search(r"under|women|U-?\d|\bB$|Olympic|futsal|beach|amateur|military|youth",c): continue
    z=NATN.get(c)
    if z: NT[r['t']]=z
NT['Q47774']='FR'
P54=collections.defaultdict(set)
for r in loadr('f_p54_*.json'): P54[r['p']].add(r['c'])
for r in loadr('f_frint.json'): P54[r['p']].add('Q47774')
t2q=collections.defaultdict(set)
for r in loadr('t2q_f_*.json'): t2q[r['n']].add(r['p'])
def qs(titles): return {q for t in titles for q in t2q.get(t,())}
ballon=qs(g['ballon']);w98=qs(g['wc']['1998']);w18=qs(g['wc']['2018']);w22=qs(g['wc']['2022']);wcw=qs(g['wcw'])|w98|w18|w22;euro=qs(g['euro'])
for q,x in oldf.items():
    if x['t'] in g['ballon']: ballon.add(q)
    if x['t'] in g['wc']['1998']: w98.add(q)
    if x['t'] in g['wc']['2018']: w18.add(q)
    if x['t'] in g['euro']: euro.add(q)
wcw|=w98|w18|w22
print('ballon',len(ballon),'98',len(w98),'18',len(w18),'22',len(w22),'cdm',len(wcw),'euro fr',len(euro))
PL={r['x']:r['l'] for r in loadr('pos_lab*.json')}
NAT2={}
wd_z={}
for r in loadr('lab_*.json'):
    if r.get('c'): wd_z[r['x']]=r['c']
    elif r.get('l') in NATN: wd_z[r['x']]=NATN[r['l']]
AL={'Zinedine Zidane':['Zizou'],'Cristiano Ronaldo':['CR7','Cristiano'],'Lionel Messi':['Leo Messi'],'Zlatan Ibrahimović':['Zlatan','Ibra'],'Antoine Griezmann':['Grizou'],'Karim Benzema':['KB9'],'Thierry Henry':['Titi Henry'],'Kylian Mbappé':['KMbappé','Mbape'],'Ronaldo':['Ronaldo Nazario','R9'],'Robert Lewandowski':['Lewy'],'Jean-Pierre Papin':['JPP'],'Diego Maradona':['Diego'],'Ousmane Dembélé':['Dembouz'],'N’Golo Kanté':['Ngolo'],'Pelé':['Roi Pelé'],'Kevin De Bruyne':['KDB'],'Didier Drogba':['Drogbut'],'Franck Ribéry':['Kaiser Franck'],'Marc-André ter Stegen':['Ter Stegen'],'Éric Cantona':['The King','Canto'],'Paul Pogba':['La Pioche'],'Pierre-Emerick Aubameyang':['Auba'],'Gianluigi Buffon':['Gigi Buffon'],'Lilian Thuram':['Tutu'],'Fabien Barthez':['Fabulous Fab']}
drop_names={'Julio Iglesias','Ahmed Ben Bella','Albert Camus'}
nf=0;skip=collections.Counter()
# budget : joueurs peu connus limités aux clubs français ; nés avant 1968 gardés seulement s'ils sont connus
FRALL=set(FRK)|set('rei bre lor cae hac bas gui ang tro acn'.split());FRINT={r['p'] for r in loadr('f_frint.json')}
POSF={k for k,v in PL.items() if v in('midfielder','forward','defender','wing half','full-back','centre-back','attacking midfielder','defensive midfielder','winger','centre-forward','central midfielder','attacker','inside forward','left winger','right winger','sweeper','stopper','wide midfielder','right-back','left back','wing-back','second striker','libero','centre back')}
for q,sl in sel.items():
    a=att.get(q)
    if not a: skip['sans fiche']+=1;continue
    if 'Q6581072' in a['sex']: skip['femme']+=1;continue
    if q not in occ and q not in oldf and not(a['pos']&POSF) and not(P54[q]&set(NT)): skip['pas footballeur']+=1;continue
    lab={k:next(iter(sorted(a[k]))) if a[k] else '' for k in ('fr','mul','en')}
    o=oldf.get(q)
    n=o['n'] if o else (lab['fr'] or lab['mul'] or lab['en'])
    n=re.sub(r'\s*\((?:\d{4}|né en \d{4}|football.*|footballer.*)\)$','',n)
    if not n or not latin(n): n=lab['en'] or n
    if not n or not latin(n) or n in drop_names: skip['nom']+=1;continue
    ys=[int(v[:4]) for v in a['b'] if v[:4].isdigit()]
    y=min(ys) if ys else (o['y'] if o else 0)
    teams=P54[q]
    zs={NT[t] for t in teams if t in NT}|(set(o['zs']) if o else set())
    other=[wd_z[v] for v in sorted(a['sp']) if v in wd_z] or [wd_z[v] for v in sorted(a['nat']) if v in wd_z]
    fr='FR' in zs or (not zs and 'FR' in other) or bool(o and o['z']=='FR')
    z=zs or set(other[:1])
    pos={PL.get(v,'') for v in a['pos']}
    al=list(AL.get(n,[]))
    for k in ('en','mul'):
        v=lab[k]
        if v and latin(v) and norm(v)!=norm(n) and not set(norm(v).split())<=set(norm(n).split()) and len(al)<3 and norm(v) not in map(norm,al): al.append(re.sub(r'\s*\(.*\)$','',v))
    if sl>=45:
        for v in sorted(a['al'],key=len):
            w=set(norm(v).split())
            if len(al)>=4: break
            if latin(v) and 2<len(v)<=len(n)+4 and not w<=set(norm(n).split()) and not set(norm(n).split())<=w and norm(v) not in map(norm,al) and not v.isupper(): al.append(v)
    al=[a for a in al if not(set(norm(n).split())<=set(norm(a).split()))]
    if not(q in FRINT or q in oldf or sl>=30 or (member[q]&FRALL and sl>=(12 if 0<y<1968 else 8)) or (not 0<y<1968 and sl>=12) or (0<y<1968 and sl>=20)): skip['peu connu']+=1;continue
    add('footballeur',n,sl,al[:4],q=q,y=y,cl=member[q],zs=zs,z=z,fr=fr,gk=bool({'goalkeeper'}&pos) or bool(o and o['gk']));nf+=1
print('footballeurs',nf,dict(skip))
exec(open('/tmp/w/build/dico_sp_trous.py').read())
F='footballeur'
CQ=[('psg','au Paris Saint-Germain',1),('om','à l’Olympique de Marseille',1),('ol','à l’Olympique lyonnais',1),('mon','à l’AS Monaco',2),('ase','à l’AS Saint-Étienne',2),('bor','aux Girondins de Bordeaux',2),('nan','au FC Nantes',2),('lil','au LOSC Lille',2),('len','au RC Lens',2),('ren','au Stade rennais',3),('nic','à l’OGC Nice',3),('tfc','au Toulouse FC',3),('mtp','au Montpellier HSC',3),('str','au RC Strasbourg',3),('aux','à l’AJ Auxerre',3),('soc','au FC Sochaux',3),('met','au FC Metz',3),
('real','au Real Madrid',1),('barca','au FC Barcelone',1),('atm','à l’Atlético de Madrid',2),('val','au Valence CF',3),('sev','au FC Séville',3),('juv','à la Juventus de Turin',1),('mil','à l’AC Milan',2),('int','à l’Inter Milan',2),('rom','à l’AS Rome',3),('nap','à Naples',3),('laz','à la Lazio Rome',3),('bay','au Bayern Munich',2),('dor','au Borussia Dortmund',2),
('mu','à Manchester United',1),('mc','à Manchester City',2),('liv','à Liverpool',1),('che','à Chelsea',1),('ars','à Arsenal',1),('tot','à Tottenham',2),('new','à Newcastle',3),('avl','à Aston Villa',3),('eve','à Everton',3),('wha','à West Ham',3),('nfo','à Nottingham Forest',3),('aja','à l’Ajax Amsterdam',2),('por','au FC Porto',3),('ben','au Benfica Lisbonne',3),
('rei','au Stade de Reims',3),('bre','au Stade brestois',3),('lor','au FC Lorient',3),('cae','au SM Caen',3),('hac','au Havre AC',3),('bas','au SC Bastia',3),('gui','à l’En Avant Guingamp',3),('ang','à Angers SCO',3),('tro','à l’ESTAC Troyes',3),('acn','à l’AS Nancy-Lorraine',3)]
for k,txt,d in CQ: cons(f'Un footballeur qui a joué {txt} (équipe première)',F,lambda x,k=k:k in x['cl'],d)
for a_,b_,txt,d in [('real','barca','au Real Madrid et au FC Barcelone',3),('psg','om','au PSG et à l’OM',3),('ars','che','à Arsenal et à Chelsea',3),('mil','int','à l’AC Milan et à l’Inter',3),('om','ol','à l’OM et à l’OL',3)]:
    cons(f'Un footballeur qui a joué à la fois {txt}',F,lambda x,a_=a_,b_=b_:{a_,b_}<=x['cl'],d)
for z,txt,d in [('FR','français',1),('BR','brésilien',1),('AR','argentin',1),('DE','allemand',1),('IT','italien',1),('ES','espagnol',1),('ENG','anglais',1),('NL','néerlandais',2),('PT','portugais',1),('BE','belge',2),('HR','croate',2),('UY','uruguayen',3),('SN','sénégalais',2),('DZ','algérien',2),('MA','marocain',2),('CI','ivoirien',2),('CM','camerounais',2)]:
    cons(f'Un footballeur international {txt}',F,lambda x,z=z:z in x['zs'],d)
AF={'SN','CI','CM','NG','GH','DZ','MA','EG','ML','GN','GA','TG','LR','TN','CD','CG','BF','CV','AO','ZM','ZA','KE','MR','KM','BJ','NE','CF','TD','MG','ZW','MZ','GM','GW','GQ','SL','LY','SD','ET','UG','TZ','RW','BI','NA','BW','MW'}
cons('Un footballeur qui a joué pour une sélection africaine',F,lambda x:bool(x['zs']&AF),2)
cons('Un footballeur qui a remporté le Ballon d’Or',F,lambda x:x['q'] in ballon,1)
cons('Un footballeur champion du monde avec la France en 1998',F,lambda x:x['q'] in w98,2)
cons('Un footballeur champion du monde avec la France en 2018',F,lambda x:x['q'] in w18,2)
cons('Un footballeur champion du monde avec l’Argentine en 2022',F,lambda x:x['q'] in w22,3)
cons('Un footballeur qui a gagné la Coupe du monde',F,lambda x:x['q'] in wcw,1)
cons('Un footballeur champion d’Europe avec la France en 1984 ou en 2000',F,lambda x:x['q'] in euro,3)
cons('Un footballeur français qui n’a jamais joué à l’OM ni au PSG',F,lambda x:x['fr'] and not {'om','psg'}&x['cl'],2)
cons('Un gardien de but (football)',F,lambda x:x['gk'],1)
cons('Un footballeur né avant 1950',F,lambda x:0<x['y']<1950,2)
cons('Un footballeur né en 2000 ou après',F,lambda x:x['y']>=2000,2)
