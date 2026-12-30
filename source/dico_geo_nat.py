# éléments naturels et subdivisions (exec dans dico_geo_build.py)
SUBV={qid(r['t']) for r in L('sub_volc')}|{'Q8072'}
def sset(r,k): return {qid(x) for x in r.get(k,'').split()}
def num(r,k): return float(r.get(k) or 0)
def frlab(r): return r.get('f') or r.get('m') or r.get('e')
def altmap(*ks):
    m=collections.defaultdict(list)
    for k in ks:
        for r in G(k): m[qid(r['i'])].append(r['a'])
    return m
PREF=re.compile(r"^((l'|la |le |les )?(île|îles|archipel|mont|monte|lac|fleuve|rivière|désert|volcan|piton|pic|massif|loch|río|rio)( de la | de l'| des | du | de | d'| )?)",re.I)
def base(n): return norm(PREF.sub('',n)) or norm(n)

class Fam:
    """classe c : un index par nom, homonymes précisés par le pays ou écartés"""
    def __init__(s,c): s.c=c; s.E=[]; s.byk={}
    def add(s,n,p,cs,co,al=(),**kw):
        k=base(n)
        if k in s.byk:
            o=s.byk[k]
            if o['co'] and co and abs(o['co'][0]-co[0])+abs(o['co'][1]-co[1])<1.5: return o
            if p<40 or not cs or cs[0] not in PNAME: return None
            n='%s (%s)'%(n,PNAME[cs[0]]); k=norm(n)
            if k in s.byk: return None
        i=add(cap(n),p,s.c,al); e=dict(i=i,n=D[i]['n'],p=p,cs=cs,co=co,**kw); s.byk[k]=e; s.E.append(e); return e
    def find(s,n): return s.byk.get(base(n))
    def q(s,t,d,pred): q(t,s.c,d,[e['i'] for e in s.E if pred(e)])
def cl(a,n): return [x for x in a if 3<=len(x)<=28 and not re.search(r'[0-9,()\[\]/]',x) and all(unicodedata.name(ch,'').startswith('LATIN') for ch in x if ch.isalpha()) and norm(x)!=norm(n)][:3]
def oldinfo(c):
    return {base(x['n']):x for x in OLD if x['c']==c}

exec(open('/tmp/w/build/dico_geo_extra.py').read())
# ---------- fleuves ----------
RV='Marne Dordogne Lot Tarn Isère Somme Charente Adour Allier Oise Cher Vienne Durance Ardèche Doubs Aisne Yonne Sarthe Indre Drôme Vilaine Hérault Aude Var Orne Creuse Loir Aube Mayenne Ain'.split()
riv={**GD('n_river'),**GD('n_riverfr')}
M={}
for r in [r for f in sorted(glob.glob(R+'mouth*_*.json')) for r in L(f[len(R):-5])]:
    e=M.setdefault(qid(r['i']),{'mo':set(),'fr':r.get('fr')})
    if 'mo' in r: e['mo'].add(qid(r['mo']))
for k,r in riv.items():
    m=M.setdefault(k,{'mo':set(),'fr':r.get('f')}); m['mo']|=sset(r,'mouth')
def down(k):
    seen=set(); todo=[k]
    while todo:
        for x in M.get(todo.pop(),{}).get('mo',()):
            if x not in seen: seen.add(x); todo.append(x)
    return seen
alt=altmap('alt_river','alt_riverfr'); old=oldinfo('fleuve')
F=Fam('fleuve')
RN={'fleuve Jaune':'Fleuve Jaune','Yangtsé':'Yangzi Jiang','Yangzi':'Yangzi Jiang','río Grande':'Rio Grande','Río Grande':'Rio Grande','Yamunâ':'Yamuna','fleuve Saint-Laurent':'Saint-Laurent'}
for k,r in sorted(riv.items(),key=lambda kv:-int(kv[1]['s'])):
    n=frlab(r)
    if not n or re.match(r'(canal|bras|delta|estuaire|réseau|système)\b',n,re.I): continue
    n=RN.get(n,re.sub(r'^(rivière|fleuve|río|rio) (?!de |du |des |Jaune|Bleu|Rouge|Noir|Blanc|Tinto|Grande|Negro)','',n))
    n=re.sub(r' \((rivière|fleuve|cours d.eau)\)$','',n)
    cs=r.get('cs','').split(); s=int(r['s']); ln=num(r,'length')
    if s<20 and not ('FR' in cs and (s>=15 or n in RV or ln>=120000 and s>=10)) and base(n) not in old: continue
    e=F.add(n,s,cs,coordp(r.get('coord')),cl(alt.get(k,[]),n),q=k,len=ln)
    if e is not None and 'q' in e and e['q']!=k and e['n']==cap(n): e['cs']=list(dict.fromkeys(e['cs']+cs))
for n,t,x in extras_('fleuve'):
    if not F.find(n):
        F.add(n,max(int(x['s']),8),x.get('cs','').split(),coordp(x.get('coord')),q=qid(x['i']),len=0)
def fr_add(n,p,cs,ct=()):
    e=F.find(n)
    if not e: e=F.add(n,p,cs,None,q=None,len=0)
    e['cs']=list(dict.fromkeys(e['cs']+cs)); return e
for x in OLD:
    if x['c']=='fleuve':
        e=F.find(x['n'])
        if not e:
            al=x.get('al',[]); e=next((F.find(a) for a in al if F.find(a)),None)
            if e: D[e['i']]['n']=x['n']; e['n']=x['n']; F.byk[base(x['n'])]=e
            else: e=F.add(x['n'],x['p'],[],None,q=None,len=0)
        D[e['i']]['al']+=[a for a in x.get('al',[]) if a not in D[e['i']]['al']]
for n in RV: fr_add(n,30,['FR'])
fr_add('Weser',70,['DE']); fr_add('Neckar',62,['DE'])
# pays manquants connus
for n,c in (('Seine','FR'),('Loire','FR'),('Garonne','FR'),('Rhône','FR CH'),('Rhin','FR DE CH AT NL LI'),('Meuse','FR BE NL'),('Moselle','FR DE LU'),('Sarre','FR DE'),('Escaut','FR BE NL'),('Nil','EG SD SS UG'),('Danube','DE AT SK HU HR RS RO BG MD UA'),('Elbe','DE CZ'),('Oder','DE PL CZ'),('Main','DE'),('Inn','DE AT CH'),('Yangzi Jiang','CN'),('Fleuve Jaune','CN'),('Mékong','CN MM LA TH KH VN'),('Amazone','BR PE CO'),('Niger','GN ML NE BJ NG'),('Congo','CD CG AO'),('Mississippi','US'),('Missouri','US'),('Colorado','US MX'),('Volga','RU'),('Don','RU'),('Ob','RU'),('Léna','RU'),('Ienisseï','RU MN'),('Amour','RU CN'),('Gange','IN BD'),('Indus','CN IN PK')):
    e=F.find(n)
    if e: e['cs']=list(dict.fromkeys(c.split()+e['cs']))
def rconts(e):
    out=conts(e['cs'],None if 'RU' not in e['cs'] else e['co'])
    if 'FR' in e['cs'] and e['co'] and e['co'][0]<-40: out={'AS'} if e['co'][1]<10 else {'AN'}
    elif 'FR' in e['cs']: out.add('Eu')
    if e['co'] and 'RU' in e['cs']:
        out=conts(['RU'],e['co'])|conts([c for c in e['cs'] if c!='RU'],None)
    return out
for ct,t,d in (('Af',"d'Afrique",1),('As',"d'Asie",2),('Eu',"d'Europe",1),('AN',"d'Amérique du Nord",2),('AS',"d'Amérique du Sud",2)):
    F.q("Un fleuve ou une rivière %s"%t,d,lambda e:ct in rconts(e))
for c,t,d in (('FR','qui coule en France',1),('DE','qui coule en Allemagne',2),('RU','qui coule en Russie',2),('CN','qui coule en Chine',2),('US','qui coule aux États-Unis',2),('ES',"qui coule en Espagne",2),('IT',"qui coule en Italie",2),('CH',"qui coule en Suisse",2),('BE',"qui coule en Belgique",2),('IN',"qui coule en Inde",2),('BR',"qui coule au Brésil",2),('CA',"qui coule au Canada",2),('GB',"qui coule au Royaume-Uni",2),('PL',"qui coule en Pologne",3)):
    F.q("Un fleuve ou une rivière %s"%t,d,lambda e:c in e['cs'] and not (c=='FR' and e['co'] and e['co'][0]<-20 and False))
F.q("Un fleuve ou une rivière de plus de 2 000 km",2,lambda e:e['len']>=2e6)
CAPR='Seine|Tamise|Tibre|Danube|Vistule|Moskova|Dniepr|Nil|Nil Bleu|Nil Blanc|Tigre|Congo|Potomac|Chao Phraya|Yamuna|Mékong|Vltava|Tage|Sprée|Manzanares|Liffey|Save|Alzette|Daugava|Néris|Outaouais|Rímac|Mapocho|Paraguay|Niger|Oubangui|Kaboul|Dâmbovița|Iskar|Koura|Vardar|Bagmati|Logone|Chari|Ciliwung|Pasig|Aar|Senne|Amstel|Fleuve Rouge|Han|Taedong|Sumida|Ljubljanica|Miljacka|Svislotch|Ichim|Bouregreg|Anacostia|Hrazdan|Molonglo|Guaire|Río de la Plata|Morača|Lana|Buriganga|Svisloch|Choluteca|Medjerda'.split('|')
capn={base(n) for n in CAPR}
F.q("Un fleuve ou une rivière qui traverse une capitale",2,lambda e:base(e['n']) in capn)
MEDN={'mer Méditerranée','mer Adriatique','mer Égée','mer Tyrrhénienne','mer Ionienne','golfe du Lion','mer Ligure','mer des Baléares','mer de Ligurie','mer d\'Alboran','golfe de Venise','mer du Nord','mer des Wadden','golfe Thermaïque','golfe de Gênes','golfe de Valence'}
def labm(k): return M.get(k,{}).get('fr') or ''
def mo1(e): return {labm(x) for x in M.get(e['q'],{}).get('mo',())} if e['q'] else set()
def mouthq(t,d,names,extra=()):
    ex={base(n) for n in extra}
    F.q(t,d,lambda e:bool({norm(x) for x in mo1(e)}&{norm(x) for x in names}) or base(e['n']) in ex)
mouthq("Un fleuve qui se jette dans la Méditerranée ou dans la mer du Nord",3,MEDN,['Rhône','Nil','Pô','Èbre','Tibre','Arno','Aude','Hérault','Var','Rhin','Elbe','Escaut','Meuse','Tamise','Weser','Humber','Ems','Glomma'])
mouthq("Un fleuve qui se jette dans l'océan Atlantique (golfes et estuaires compris)",2,{'océan Atlantique','golfe de Gascogne','golfe de Guinée','estuaire de la Gironde','Gironde','golfe du Saint-Laurent','Río de la Plata','mer Celtique','golfe de Cadix'},['Loire','Garonne','Dordogne','Adour','Charente','Vilaine','Tage','Douro','Guadalquivir','Guadiana','Minho','Amazone','Congo','Niger','Sénégal','Gambie','Orange','Saint-Laurent','Hudson','Shannon','São Francisco','Paraná','Orénoque','Volta'])
for riv_,t,d in (('Seine',"de la Seine",2),('Loire',"de la Loire",2),('Rhône',"du Rhône",2),('Garonne',"de la Garonne",2),('Rhin',"du Rhin",2),('Danube',"du Danube",2),('Amazone',"de l'Amazone",2),('Mississippi',"du Mississippi",2)):
    tq=F.find(riv_)['q']
    extra={'Seine':['Marne','Oise','Aube','Yonne','Aisne'],'Loire':['Allier','Cher','Indre','Vienne','Maine','Creuse','Loir','Sarthe','Mayenne','Nièvre'],'Rhône':['Saône','Isère','Drôme','Durance','Ardèche','Ain','Doubs','Gard','Arve'],'Garonne':['Lot','Tarn','Gers','Ariège','Aveyron'],'Rhin':['Moselle','Main','Neckar','Ruhr','Aar','Sarre','Ill','Lahn'],'Danube':['Inn','Isar','Save','Drave','Tisza','Prout','Morava','Siret','Olt'],'Amazone':['Rio Negro','Madeira','Tapajós','Xingu','Purus','Juruá','Ucayali','Marañón'],'Mississippi':['Missouri','Ohio','Arkansas','Tennessee','Illinois','Rivière Rouge']}[riv_]
    ex={base(n) for n in extra}
    F.q("Un affluent %s (direct ou indirect)"%t,d,lambda e:(e['q'] and tq in down(e['q']) and base(e['n'])!=base(riv_)) or base(e['n']) in ex)

# ---------- montagnes ----------
mnt=GD('n_mount'); alt=altmap('alt_mount','alt_range'); old=oldinfo('montagne')
massif=collections.defaultdict(set)
for r in G('massifs'): massif[qid(r['i'])].add(qid(r['root']))
MT=Fam('montagne')
for k,r in sorted(mnt.items(),key=lambda kv:-int(kv[1]['s'])):
    n=frlab(r)
    if not n or re.match(r'(caldeira|cratère|champ|province|dorsale|volcan de boue|chaîne|liste)\b',n,re.I) or re.match(r'(île|îles) ',n,re.I): continue
    n=re.sub(r' \((volcan|montagne|massif)\)$','',n)
    ts=sset(r,'ts'); co=coordp(r.get('coord'))
    rg=set().union(*[massif.get(x,set())|{x} for x in sset(r,'ranges')]) if r.get('ranges') else set()
    al=cl(alt.get(k,[]),n)
    if n.lower().startswith('mont ') and not n[5:].lower().startswith(('de ','des ','du ','d\'','blanc','saint')): al=[n[5:]]+al
    MT.add(n,int(r['s']),r.get('cs','').split(),co,al,alt=num(r,'elev'),volc=bool(ts&SUBV),rg=rg)
for x in OLD:
    if x['c']=='montagne':
        e=MT.find(x['n']) or next((MT.find(a) for a in x.get('al',[]) if MT.find(a)),None)
        if not e: e=MT.add(x['n'],x['p'],[],None,alt=0,volc=False,rg=set())
        D[e['i']]['al']+=[a for a in x.get('al',[]) if a not in D[e['i']]['al']]
for n,t,x in extras_('montagne'):
    n={'Caldeira de Yellowstone':'Yellowstone','Vulcano':'Vulcano','Pic du Canigou':'Canigou','Mont Gerbier-de-Jonc':'Gerbier-de-Jonc'}.get(n,n)
    al=['Canigou'] if n=='Canigou' else []
    e=MT.find(n)
    if e:
        if t in XV: e['volc']=True
        e['cs']=list(dict.fromkeys(e['cs']+x.get('cs','').split()))
    else: MT.add(n,int(x['s']),x.get('cs','').split(),coordp(x.get('coord')),al,alt=float(x.get('elev') or 0),volc=t in XV,rg=set())
e=MT.add('La Soufrière',60,['FR'],(-61.663,16.044),['Soufrière','Soufrière de Guadeloupe'],alt=1467,volc=True,rg=set()) if not MT.find('La Soufrière') else MT.find('La Soufrière')
if e: e['volc']=True; e['cs']=list(dict.fromkeys(e['cs']+['FR']))
if not MT.find('Uluru'): MT.add('Uluru',70,['AU'],(131.036,-25.345),['Ayers Rock','Uluṟu'],alt=863,volc=False,rg=set())
_e=MT.find('Rwenzori')
if _e: _e['cs']=['UG','CD']; _e['co']=(29.87,0.39); D[_e['i']]['al']+=['Ruwenzori']
def mc(e): return conts(e['cs'],e['co'])
def inbox(e,x0,x1,y0,y1): return e['co'] and x0<=e['co'][0]<=x1 and y0<=e['co'][1]<=y1
MT.q("Un volcan",1,lambda e:e['volc'])
MT.q("Un sommet de plus de 8 000 mètres",2,lambda e:8000<e['alt']<8900)
MT.q("Un sommet de plus de 5 000 mètres",2,lambda e:5000<e['alt']<8900)
MT.q("Un sommet de l'Himalaya",2,lambda e:'Q5451' in e['rg'] or (e['alt']>6000 and inbox(e,72,96,27,36.5)))
MT.q("Un sommet des Alpes",2,lambda e:'Q1286' in e['rg'] or (e['alt']>1800 and inbox(e,5.6,16,44,48) and set(e['cs'])&S('FR IT CH AT DE SI LI')))
MT.q("Un sommet des Pyrénées",2,lambda e:'Q12431' in e['rg'] or (e['alt']>1400 and inbox(e,-2,3,42.3,43.2)))
MT.q("Un sommet de la cordillère des Andes",2,lambda e:'Q5456' in e['rg'] or (e['alt']>3500 and set(e['cs'])&S('AR CL PE BO EC CO VE') and e['co'] and e['co'][0]<-62))
for c,t in (('Eu',"d'Europe"),('As',"d'Asie"),('Af',"d'Afrique"),('AN',"d'Amérique du Nord"),('AS',"d'Amérique du Sud"),('Oc',"d'Océanie")):
    MT.q("Une montagne ou un volcan %s"%t,2,lambda e:c in mc(e))
for c,t,d in (('FR',"situé (au moins en partie) en France, outre-mer compris",2),('IT',"d'Italie",2),('US',"des États-Unis",2),('JP',"du Japon",3),('ID',"d'Indonésie",3),('CH',"de Suisse",2)):
    MT.q("Une montagne ou un volcan %s"%t,d,lambda e:c in e['cs'])
MT.q("Un volcan d'Asie",3,lambda e:e['volc'] and 'As' in mc(e))
MT.q("Un volcan d'Europe",2,lambda e:e['volc'] and 'Eu' in mc(e))

# ---------- îles ----------
isl=GD('n_isle'); alt=altmap('alt_isle'); old=oldinfo('ile')
WT={qid(r['i']):(r.get('fr') or '',set()) for r in G('waters')}
for r in G('waters'):
    if 't' in r: WT[qid(r['i'])][1].add(qid(r['t']))
INLAND={'Q4022','Q23397','Q47521','Q573344','Q131681','Q12323','Q188025','Q491713','Q1210950'}
SEAT={'Q165','Q9430','Q37901','Q39594','Q204894','Q1322134','Q986177'}
I=Fam('ile')
def zones(lon,lat):
    z=set()
    if -88<=lon<=-59 and 9<=lat<=23.5 and not (lon<-84 and lat<9): z|={'car','atl'}
    if 30<=lat<=46 and -5.5<=lon<=36.5 and not (lat>40.6 and lon>26.5): return {'med'}
    if z: return z
    if 53<=lat<=66 and 10<=lon<=31: return set()
    if lat>66 or lat>60 and -100<lon<-60: z.add('arct')
    if -100<lon<20 and not (lat<15 and lon<-68) and lat<72: z.add('atl')
    if lon>=116 or lon<-100 or (lat<15 and lon<-68) or (100<=lon<116 and lat>0): z.add('pac')
    if 20<=lon<100 and lat<30 or (95<=lon<=130 and lat<0): z.add('ind')
    if 20<=lon<=48 and lat>40: z-={'ind'}
    return z
for k,r in sorted(isl.items(),key=lambda kv:-int(kv[1]['s'])):
    n=frlab(r); co=coordp(r.get('coord'))
    if not n or not co or re.match(r'(atoll de Bikini$|liste|région|province)',n,re.I) or re.search(r'(?i)^(caraïbes|aéroport|parc|république|réserve|monument)|^îles de la mer',n): continue
    n=re.sub(r' \((île|archipel)\)$','',n); n=re.sub(r'^île (?!de |d\'|du |des |aux |à |au )(?=[A-ZÉÎ])',lambda m:'Île ',n)
    w=sset(r,'waters'); inland=bool(w) and all(WT.get(x,('',set()))[1]&INLAND and not WT.get(x,('',set()))[1]&SEAT for x in w)
    if inland: continue
    cs=r.get('cs','').split()
    al=cl(alt.get(k,[]),n)
    b=PREF.sub('',n)
    if norm(b)!=norm(n) and len(b)>2: al=[cap(b)]+al
    if base(n) in PAYSK or norm(n) in PAYSK:
        i=PAYSK.get(norm(n),PAYSK.get(base(n))); e=dict(i=i,n=D[i]['n'],cs=cs,co=co,z=zones(*co)); I.E.append(e); I.byk[base(n)]=e
    else: I.add(n,int(r['s']),cs,co,al,z=zones(*co))
    for x in w:
        nm=WT.get(x,('',set()))[0]
        e=I.find(n)
        if e:
            if re.search(r'Méditerranée|Adriatique|Égée|Tyrrhénienne|Ionienne',nm): e['z']=e['z']|{'med'}
            if 'Caraïbes' in nm or 'Antilles' in nm: e['z']|={'car'}
            for o,t in (('Atlantique','atl'),('Pacifique','pac'),('Indien','ind')):
                if o in nm: e['z']|={t}
IA={'Saint-Barthélemy':['Saint-Barth'],'Les Saintes':['Saintes'],'Açores':['Azores'],'Îles Canaries':['Canaries'],'Îles Malouines':['Malouines','Falkland'],'Saint-Barthélemy':['Saint-Barth'],'Îles Baléares':['Baléares'],'Bora-Bora':['Bora Bora'],'Galápagos':['Galapagos'],'Svalbard':['Spitzberg']}
for n,t,x in extras_('ile'):
    co=coordp(x.get('coord'))
    if not co or n=='Îles Fortunées' or n=='Zakynthos': continue
    cs=x.get('cs','').split()
    if base(n) in PAYSK or norm(n) in PAYSK:
        i=PAYSK.get(norm(n),PAYSK.get(base(n))); e=dict(i=i,n=D[i]['n'],cs=cs,co=co,z=zones(*co)); I.E.append(e); I.byk[base(n)]=e
        continue
    n={'Saint-Barthélemy':'Saint-Barthélemy','Îles Galápagos':'Galápagos','Île de Porquerolles':'Porquerolles'}.get(n,n)
    e=I.find(n)
    if not e: e=I.add(n,int(x['s']),cs,co,IA.get(n,[]),z=zones(*co))
    if e:
        e['z']=e['z']|zones(*co); e['cs']=list(dict.fromkeys(e['cs']+cs))
        if n=='Nouvelle-Calédonie': e['cs']=['FR']
# entrées et réponses de la v1
OLDQ={z['t']:[OLD[i] for i in z['a']] for z in V1['q']}
def v1idx(fam,x):
    k=base(x['n'])
    if x['c']=='pays':
        if fam is I: return PAYSK[norm(x['n'])]
        e=fam.find(x['n'])
        return e['i'] if e else None
    e=fam.find(x['n']) or next((fam.find(a) for a in x.get('al',[]) if fam.find(a)),None)
    if not e: e=fam.add(x['n'],x['p'],[],None,x.get('al',[]),z=set())
    return e['i'] if e else None
for x in OLD:
    if x['c']=='ile': v1idx(I,x)
for w,t,d in (('med',"de la mer Méditerranée",1),('atl',"de l'océan Atlantique (Caraïbes comprises ou non)",2),('pac',"de l'océan Pacifique",2),('ind',"de l'océan Indien",2),('car',"de la mer des Caraïbes",2)):
    I.q("Une île, un archipel ou un pays insulaire %s"%t,d,lambda e:w in e['z'])
for c,t,d in (('FR','française',1),('GR','grecque',1),('ES','espagnole',1),('IT',"italienne",2),('ID',"d'Indonésie (au moins en partie)",2),('GB','britannique',2),('JP','japonaise',2),('US',"des États-Unis",2),('CA',"du Canada",3),('PH',"des Philippines",3),('DK',"du Danemark (Groenland compris)",3),('HR',"de Croatie",3),('AU',"d'Australie",3)):
    I.q("Une île ou un archipel %s"%t if c not in ('FR','GR','ES','IT','ID','GB','JP') else "Une île %s"%t,d,lambda e:c in e['cs'] and D[e['i']]['c']=='ile' or (c in e['cs'] and D[e['i']]['n'] in ('Islande',)))

# ---------- mers, golfes, détroits ----------
# nom|bordures (EU AS AF AM OC FR)|type (m : mer/océan/golfe ; d : détroit)|alias
SEAS='''Océan Atlantique|EU AM AF FR|m|Atlantique
Océan Pacifique|AS AM OC|m|Pacifique
Océan Indien|AS AF OC|m|
Océan Arctique|EU AM AS|m|Océan Glacial Arctique
Océan Austral||m|Océan Antarctique
Mer Méditerranée|EU AS AF FR|m|Méditerranée
Mer Noire|EU AS|m|
Mer Caspienne|EU AS|m|
Mer Morte|AS|m|
Mer d'Aral|AS|m|Aral
Mer du Nord|EU FR|m|
Mer Baltique|EU|m|Baltique
Mer Rouge|AS AF|m|
Manche|EU FR|m|La Manche
Mer Adriatique|EU|m|Adriatique
Mer Égée|EU AS|m|
Mer Ionienne|EU|m|
Mer Tyrrhénienne|EU|m|
Mer Ligure|EU FR|m|Mer de Ligurie
Mer des Baléares|EU|m|
Mer d'Alboran|EU AF|m|
Mer de Marmara|EU AS|m|Marmara
Mer d'Azov|EU|m|
Mer d'Irlande|EU|m|
Mer Celtique|EU FR|m|
Mer d'Iroise|EU FR|m|Iroise
Mer de Norvège|EU|m|
Mer du Groenland|EU AM|m|
Mer de Barents|EU|m|
Mer Blanche|EU|m|
Mer de Kara|AS EU|m|
Mer des Laptev|AS|m|
Mer de Sibérie orientale|AS|m|
Mer des Tchouktches|AS AM|m|
Mer de Béring|AS AM|m|
Mer de Beaufort|AM|m|
Mer de Baffin|AM|m|Baie de Baffin
Mer du Labrador|AM|m|
Baie d'Hudson|AM|m|
Golfe du Saint-Laurent|AM|m|
Golfe du Mexique|AM|m|
Mer des Caraïbes|AM|m|Mer des Antilles
Mer des Sargasses|AM|m|Sargasses
Golfe de Californie|AM|m|Mer de Cortés
Golfe d'Alaska|AM|m|
Golfe du Panama|AM|m|
Golfe du Venezuela|AM|m|
Golfe de Gascogne|EU FR|m|
Golfe du Lion|EU FR|m|
Golfe de Saint-Malo|EU FR|m|
Golfe du Morbihan|EU FR|m|
Golfe de Porto|EU FR|m|
Golfe de Saint-Tropez|EU FR|m|
Golfe d'Ajaccio|EU FR|m|
Golfe de Gênes|EU|m|
Golfe de Venise|EU|m|
Golfe de Tarente|EU|m|
Golfe de Naples|EU|m|Baie de Naples
Golfe de Corinthe|EU|m|
Golfe de Gabès|AF|m|
Golfe de Syrte|AF|m|
Golfe de Cadix|EU|m|
Golfe de Finlande|EU|m|
Golfe de Botnie|EU|m|
Golfe de Riga|EU|m|
Golfe de Guinée|AF|m|
Golfe d'Aden|AS AF|m|
Golfe d'Aqaba|AS AF|m|
Golfe de Suez|AF AS|m|
Golfe Persique|AS|m|Golfe Arabique
Golfe d'Oman|AS|m|Mer d'Oman
Mer d'Arabie|AS|m|Mer d'Oman
Golfe du Bengale|AS|m|Baie du Bengale
Mer d'Andaman|AS|m|
Golfe de Thaïlande|AS|m|
Golfe du Tonkin|AS|m|
Mer de Chine méridionale|AS|m|Mer de Chine
Mer de Chine orientale|AS|m|Mer de Chine
Mer Jaune|AS|m|
Mer de Bohai|AS|m|Golfe de Bohai
Mer du Japon|AS|m|Mer de l'Est
Mer d'Okhotsk|AS|m|
Mer des Philippines|AS OC|m|
Mer de Sulu|AS|m|
Mer de Célèbes|AS|m|
Mer de Java|AS|m|
Mer de Banda|AS OC|m|
Mer de Flores|AS|m|
Mer de Timor|AS OC|m|
Mer d'Arafura|AS OC|m|
Mer de Corail|OC|m|
Mer de Tasman|OC|m|
Mer de Ross||m|
Mer de Weddell||m|
Golfe de Carpentarie|OC|m|
Grande Baie australienne|OC|m|
Mer de Wadden|EU|m|
Mer d'Écosse|EU|m|
Mer des Hébrides|EU|m|
Détroit de Gibraltar||d|Gibraltar
Détroit du Bosphore||d|Bosphore
Détroit des Dardanelles||d|Dardanelles
Pas de Calais||d|Détroit du Pas de Calais
Détroit de Bonifacio||d|Bouches de Bonifacio
Détroit de Messine||d|
Détroit d'Otrante||d|
Détroit de Sicile||d|Canal de Sicile
Détroit de Kertch||d|
Détroit de Béring||d|
Détroit d'Ormuz||d|Ormuz
Détroit de Bab-el-Mandeb||d|Bab-el-Mandeb
Détroit de Malacca||d|Malacca
Détroit de Magellan||d|Magellan
Passage de Drake||d|Détroit de Drake
Détroit de la Sonde||d|
Détroit de Taïwan||d|Détroit de Formose
Détroit de Corée||d|
Détroit de La Pérouse||d|
Détroit de Tsugaru||d|
Détroit de Torres||d|
Détroit de Cook||d|
Détroit de Bass||d|
Canal du Mozambique||d|
Détroit de Floride||d|
Détroit de Davis||d|
Détroit du Danemark||d|
Détroit d'Hudson||d|
Détroit de Palk||d|
Détroit de Tiran||d|
Øresund||d|Sund
Skagerrak||d|
Cattégat||d|Kattegat
Détroit de Menai||d|
Détroit de Lombok||d|'''
rows=[l.split('|') for l in SEAS.split('\n')]
sp={}
for k in ('n_sea','n_lake'):
    for r in G(k):
        if r.get('f'): sp[norm(r['f'])]=max(sp.get(norm(r['f']),0),int(r['s']))
oldp={norm(x['n']):x['p'] for x in OLD if x['c']=='mer'}
miss=[n for n,*_ in rows if norm(n) not in sp and norm(n) not in oldp]
if miss:
    T=sorted({v for n in miss for v in (n,n[0].lower()+n[1:])})
    r=sq('seap_'+str(len(T)),'SELECT ?t ?s WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t. ?i wikibase:sitelinks ?s }'%' '.join(json.dumps(t,ensure_ascii=False)+'@fr' for t in T)) or []
    for x in r: sp[norm(x['t'])]=int(x['s'])
SEA=Fam('mer')
ALT_T={'Mer de Baffin':'Baie de Baffin','Golfe du Panama':'Golfe de Panama','Golfe de Naples':'Baie de Naples','Mer de Wadden':'Mer des Wadden','Détroit du Bosphore':'Bosphore','Détroit de Bonifacio':'Bouches de Bonifacio',"Détroit d'Otrante":"Canal d'Otrante",'Détroit de Sicile':'Canal de Sicile','Détroit de Bab-el-Mandeb':'Bab-el-Mandeb','Détroit du Danemark':'Détroit de Danemark','Détroit de Menai':'Détroit du Menai'}
r=sq('seap_alt','SELECT ?t ?s WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t. ?i wikibase:sitelinks ?s }'%' '.join(json.dumps(t,ensure_ascii=False)+'@fr' for t in ALT_T.values())) or []
got={x['t']:int(x['s']) for x in r}
for n,t in ALT_T.items():
    if t in got: sp[norm(n)]=got[t]
for n,tags,ty,al in rows:
    p=oldp.get(norm(n)) or sp.get(norm(n))
    if not p: print('mer sans p',n); p=25
    i=add(n,p,'mer',[al] if al else ()); SEA.E.append(dict(i=i,n=n,tags=S(tags),ty=ty))
for t,txt,d in (('EU',"qui borde l'Europe",1),('AS',"qui borde l'Asie",2),('AM',"qui borde le continent américain",2),('FR',"qui borde la France métropolitaine",2),('AF',"qui borde l'Afrique",2),('OC',"qui borde l'Océanie",3)):
    SEA.q("Une mer, un océan ou un golfe %s"%txt,d,lambda e:t in e['tags'] and e['ty']=='m')
SEA.q("Un détroit (ou un passage maritime)",2,lambda e:e['ty']=='d')
SEA.q("Un golfe (ou une baie)",2,lambda e:re.match(r'(Golfe|Baie|Grande Baie)',e['n']))

# ---------- lacs ----------
lk=GD('n_lake'); alt=altmap('alt_lake'); LK=Fam('lac')
SEAI={norm(D[e['i']]['n']):e['i'] for e in SEA.E}
for k,r in sorted(lk.items(),key=lambda kv:-int(kv[1]['s'])):
    n=frlab(r); co=coordp(r.get('coord'))
    if not n or not co or re.match(r'(bassin|piscine|bouches|port|pearl|corne|lagune de venise|réservoir d)',n,re.I) or re.search(r'Agassiz|Bonneville',n): continue
    n={'Léman':'Lac Léman'}.get(n,n)
    cs=r.get('cs','').split()
    if norm(n) in SEAI: LK.E.append(dict(i=SEAI[norm(n)],cs=cs,co=co)); continue
    b=PREF.sub('',n); al=cl(alt.get(k,[]),n)
    if norm(b)!=norm(n) and len(b)>2: al=[cap(b)]+al
    LK.add(n,int(r['s']),cs,co,al)
for n,t,x in extras_('lac'):
    n=n if n.lower().startswith(('lac','étang')) else 'Lac '+n
    co=coordp(x.get('coord')); b=PREF.sub('',n); b=re.sub(r'^Étang de ','',b)
    if not LK.find(n): LK.add(n,int(x['s']),x.get('cs','').split() or (['FR'] if co and -5<co[0]<8 and 42<co[1]<51 else []),co,[cap(b)] if norm(b)!=norm(n) else [])
def lc(e): return conts(e['cs'],e['co'])
LK.q("Un lac (n'importe où dans le monde)",1,lambda e:True)
for c,t,d in (('Eu',"d'Europe",1),('Af',"d'Afrique",2),('As',"d'Asie",2),('AN',"d'Amérique du Nord",2),('AS',"d'Amérique du Sud",3)):
    LK.q("Un lac %s"%t,d,lambda e:c in lc(e))
for c,t,d in (('FR','de France (même partagé)',2),('CH','de Suisse (même partagé)',2),('IT',"d'Italie (même partagé)",2),('US',"des États-Unis (même partagé)",2),('RU',"de Russie (même partagé)",3),('CA',"du Canada (même partagé)",2)):
    LK.q("Un lac %s"%t,d,lambda e:c in e['cs'])

# ---------- déserts ----------
ds=GD('n_desert'); alt=altmap('alt_desert'); DS=Fam('desert')
for k,r in sorted(ds.items(),key=lambda kv:-int(kv[1]['s'])):
    n=frlab(r); co=coordp(r.get('coord'))
    if not n or re.match(r'(parc|hautes|steppe|great salt|saryesik|los)',n,re.I) or not (co or r.get('cs')): continue
    b=PREF.sub('',n); al=cl(alt.get(k,[]),n)
    if norm(b)!=norm(n) and len(b)>2: al=[cap(b)]+al
    n={'Sinaï':'Désert du Sinaï','Néguev':'Désert du Néguev'}.get(n,n)
    DS.add(n,int(r['s']),r.get('cs','').split(),co,al)
DS.q("Un désert",1,lambda e:True)
for c,t in (('Af',"d'Afrique"),('As',"d'Asie (Proche-Orient compris)"),('AN',"d'Amérique du Nord"),('Oc',"d'Australie")):
    DS.q("Un désert %s"%t,2,lambda e:c in conts(e['cs'],e['co']) or (c=='Af' and e['n'] in ('Sahara',)))

# ---------- États des États-Unis ----------
US=Fam('etat'); alt=altmap('alt_usstate')
for k,r in GD('n_usstate').items():
    n=frlab(r); US.add(n,int(r['s']),['US'],None,[r['e']] if r.get('e') and norm(r['e'])!=norm(n) else [])
assert len(US.E)==50,len(US.E)
def usq(t,d,names):
    ks=[US.find(n) for n in names.split('|')]; assert all(ks),(t,[n for n in names.split('|') if not US.find(n)])
    q(t,'etat',d,[e['i'] for e in ks])
US.q("Un État des États-Unis",1,lambda e:True)
usq("Un État des États-Unis sur la côte atlantique",2,'Maine|New Hampshire|Massachusetts|Rhode Island|Connecticut|New York|New Jersey|Delaware|Maryland|Virginie|Caroline du Nord|Caroline du Sud|Géorgie|Floride')
usq("Un État des États-Unis traversé ou longé par le Mississippi",3,'Minnesota|Wisconsin|Iowa|Illinois|Missouri|Kentucky|Tennessee|Arkansas|Mississippi|Louisiane')
usq("Un État des États-Unis frontalier du Canada",2,'Alaska|Washington|Idaho|Montana|Dakota du Nord|Minnesota|Michigan|Wisconsin|New York|Vermont|New Hampshire|Maine|Ohio|Pennsylvanie')
usq("Un État des États-Unis à l'ouest du Mississippi",2,'Washington|Oregon|Californie|Nevada|Idaho|Montana|Wyoming|Utah|Arizona|Colorado|Nouveau-Mexique|Dakota du Nord|Dakota du Sud|Nebraska|Kansas|Oklahoma|Texas|Minnesota|Iowa|Missouri|Arkansas|Louisiane|Alaska|Hawaï')
US.q("Un État des États-Unis dont le nom commence par M",3,lambda e:e['n'].startswith('M'))

# ---------- subdivisions étrangères ----------
def prov(k,t,d,names,extra=()):
    rows={}
    for r in G(k):
        n=re.sub(r"^(canton (de |d'|des |du )|province (de |d'))",'',frlab(r) or '')
        rows[norm(n)]=(n,int(r['s']),r)
    if k=='n_esreg':
        for r in L('esplus'): rows[norm(r['t'])]=(r['t'],int(r['s']),{})
    a=[]
    for n in names.split('|'):
        disp,*al=n.split('/')
        x=next((rows[norm(v)] for v in [disp]+al if norm(v) in rows),None)
        if not x: print('province absente',t,disp); continue
        a.append(add(disp,x[1],'province',al))
    q(t,'province',d,a)
prov('n_itreg',"Une région d'Italie",2,"Sicile|Sardaigne|Toscane|Lombardie|Latium|Piémont|Pouilles|Calabre|Vénétie|Abruzzes|Émilie-Romagne|Campanie|Ligurie|Vallée d'Aoste|Basilicate|Ombrie|Trentin-Haut-Adige|Marches|Frioul-Vénétie Julienne|Molise")
prov('n_esreg',"Une région (communauté autonome) d'Espagne",2,"Catalogne|Îles Canaries/Canaries|Andalousie|Galice|Pays basque|Aragon|Asturies|Castille-et-León|Communauté valencienne|Cantabrie|Estrémadure|Castille-La Manche|Région de Murcie/Murcie|La Rioja|Communauté de Madrid/Madrid|Îles Baléares/Baléares|Navarre")
prov('n_deland',"Un Land (région) d'Allemagne",2,"Bavière|Bade-Wurtemberg|Rhénanie-du-Nord-Westphalie|Hesse|Saxe|Brandebourg|Thuringe|Basse-Saxe|Rhénanie-Palatinat|Sarre|Schleswig-Holstein|Mecklembourg-Poméranie-Occidentale|Saxe-Anhalt|Berlin|Hambourg|Brême/Land de Brême")
prov('n_chcant',"Un canton suisse",2,"Grisons|Tessin|Valais|Vaud|Berne|Argovie|Schwytz|Genève|Jura|Glaris|Zurich|Lucerne|Fribourg|Saint-Gall|Neuchâtel|Uri|Zoug|Bâle-Campagne|Appenzell Rhodes-Extérieures|Appenzell Rhodes-Intérieures|Nidwald|Schaffhouse|Thurgovie|Soleure|Bâle-Ville|Obwald")
prov('n_caprov',"Une province ou un territoire du Canada",2,"Québec|Ontario|Colombie-Britannique|Alberta|Manitoba|Nouvelle-Écosse|Saskatchewan|Nunavut|Terre-Neuve-et-Labrador/Terre-Neuve|Nouveau-Brunswick|Yukon|Île-du-Prince-Édouard|Territoires du Nord-Ouest")
prov('n_beprov',"Une province de Belgique",2,"Limbourg|Flandre-Occidentale|Brabant flamand|Hainaut|Flandre-Orientale|Anvers/province d'Anvers|Liège|Brabant wallon|Namur|Luxembourg")

# ---------- union avec les réponses v1 (relues à la main) ----------
NOUNION={"Une montagne ou un volcan d'Afrique":{'Teide','Mont Sinaï'},'Une ville qui a un métro':NOMET}
FAMS={'fleuve':F,'montagne':MT,'ile':I}
CITI={norm(D[x['i']]['n']):x['i'] for x in CITY}
for t,a in OLDQ.items():
    z=next((z for z in Q if z['t']==t),None)
    if not z or z['c'] not in ('ville','fleuve','montagne','ile','mer'): continue
    for x in a:
        if x['n'] in NOUNION.get(t,()): continue
        if x['n']=='Santiago du Chili': x=dict(x,n='Santiago',c='capitale')
        if z['c']=='ville': i=CITI.get(norm(x['n']),IX.get((norm(x['n']),x['c'])))
        elif z['c']=='mer': i=IX.get((norm(x['n']),'mer'))
        else: i=v1idx(FAMS[z['c']],x)
        if i is None: print('v1 perdu',t,x['n']); continue
        if i not in z['a']: z['a'].append(i)
# retraits repris de fus_out.py
for t,names in NOUNION.items():
    z=next(z for z in Q if z['t']==t); z['a']=[i for i in z['a'] if D[i]['n'] not in names]

D[IX[('santiago','capitale')]]['al'].append('Santiago du Chili')
