#!/usr/bin/env python3
"""Fabrique /tmp/w/src/fus/sp.json (jeu La fusée, sport). Relançable.
Collecte (cache) : scripts p.py, i.py, l.py, e.py, g.py dans /tmp/w/src/fus/cache_sp/."""
import json,re,os,sys,glob,unicodedata,collections,subprocess
C='/tmp/w/src/fus/cache_sp/';os.chdir(C);sys.path.insert(0,C);sys.path.insert(0,'/tmp/w/build')
if not os.path.exists('sel2.json'):
    for s in ('p.py','l.py','i.py','e.py','g.py'): subprocess.run([sys.executable,s],check=True)
import time,urllib.request,urllib.parse
from f import P as F1P,C as F1C,rows,get as f1get,flat
from wp import fetch
L=json.load(open('lists.json'));S=json.load(open('sel2.json'));F1=json.load(open('f1sel.json'))
def deck(s): return {x['q']:x for x in json.load(open(f'/tmp/w/src/{s}/deck.json'))['items']}
def norm(s): return ' '.join(re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s.lower().replace('ø','o').replace('đ','d').replace('ł','l')).encode('ascii','ignore').decode()).split())
def strip(t): return re.sub(r'\s*\(.*\)$','',t)
def sparql(sp,f):
    if not os.path.exists(f):
        for i in range(6):
            try:
                r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':sp,'format':'json'}).encode(),headers={'User-Agent':'planete-huit-build/1.0'}),timeout=90).read();break
            except Exception as e: print(e);time.sleep(15*(i+1))
        open(f,'wb').write(r);time.sleep(1)
    return [{k:v['value'] for k,v in b.items()} for b in json.load(open(f))['results']['bindings']]
def field(s,name):
    m=re.search(r'\|[ \t]*'+name+r'[ \t]*=[ \t]*((?:\[\[[^\]]*\]\]|\{\{(?:[^{}]|\{\{[^{}]*\}\})*\}\}|[^|\n])*)',s)
    return re.sub(r'<!--.*?-->|<ref[^>]*/>|<ref.*?</ref>|<ref.*','',m[1]).strip() if m else ''
def links(s): return [x.split('#')[0].strip() for x in re.findall(r'\[\[([^\]|]+)',s)]

D=[];Q=[];seen=collections.Counter()
def add(n,p,c,al=(),**k):
    e={'n':n,'p':int(p),'c':c}
    al=[a for a in dict.fromkeys(al) if a and a!=n]
    if al: e['al']=al
    D.append(dict(e,**k));return D[-1]
def cons(t,typ,pred,d,model,mini=6,maxf=.62):
    pool=[(i,x) for i,x in enumerate(D) if x['c']==typ]
    a=[i for i,x in pool if pred(x)]
    if len(a)<mini or len(a)>maxf*len(pool): print('  REJET',len(a),'/',len(pool),t);return
    Q.append({'t':t,'c':typ,'d':d,'a':a,'m':model})

# ================= FOOTBALL
ibf=json.load(open('ib_foot.json'))
CLUBS={'psg':r'Paris Saint-Germain( F\.?C\.?)?','real':r'Real Madrid( CF| C\.F\.| Club de Fútbol)?','barca':r'FC Barcelona','om':r'(Olympique de Marseille|Olympique Marseille)',
'ol':r'Olympique Lyonnais','mon':r'AS Monaco( FC)?','juv':r'Juventus( FC| F\.C\.)?','mil':r'(A\.?C\.? Milan|AC Milan)','int':r'(Inter Milan|FC Internazionale Milano)',
'bay':r'(FC )?Bayern Munich','dor':r'Borussia Dortmund','mu':r'Manchester United F\.?C\.?','mc':r'Manchester City F\.?C\.?','liv':r'Liverpool F\.?C\.?','che':r'Chelsea F\.?C\.?',
'ars':r'Arsenal F\.?C\.?','tot':r'Tottenham Hotspur F\.?C\.?','atm':r'Atl[eé]tico (de )?Madrid','aja':r'(AFC Ajax|Ajax)','por':r'FC Porto','ben':r'(S\.L\. Benfica|SL Benfica)',
'ase':r'AS Saint-[ÉE]tienne','bor':r'(FC )?Girondins de Bordeaux( FC)?|FC Girondins de Bordeaux','rom':r'(AS Roma|A\.S\. Roma)','nap':r'(SSC Napoli|S\.S\.C\. Napoli)','new':r'Newcastle United F\.?C\.?','val':r'Valencia CF','lil':r'Lille OSC','nan':r'FC Nantes'}
NAT={'France':'FR','Brazil':'BR','Argentina':'AR','Germany':'DE','West Germany':'DE','Italy':'IT','Spain':'ES','England':'ENG','Netherlands':'NL','Portugal':'PT','Belgium':'BE','Croatia':'HR','Uruguay':'UY','Colombia':'CO','Mexico':'MX','Poland':'PL','Denmark':'DK','Sweden':'SE','Norway':'NO','Switzerland':'CH','Austria':'AT','Senegal':'SN','Ivory Coast':'CI','Cameroon':'CM','Nigeria':'NG','Ghana':'GH','Algeria':'DZ','Morocco':'MA','Egypt':'EG','Japan':'JP','South Korea':'KR','United States':'US','Wales':'WLS','Scotland':'SCT','Northern Ireland':'NIR','Republic of Ireland':'IE','Serbia':'RS','Russia':'RU','Soviet Union':'SU','Ukraine':'UA','Turkey':'TR','Chile':'CL','Czech Republic':'CZ','Czechoslovakia':'CS','Greece':'GR','Hungary':'HU','Slovenia':'SI','Slovakia':'SK','Bosnia and Herzegovina':'BA','Montenegro':'ME','North Macedonia':'MK','Georgia':'GE','Canada':'CA','Ecuador':'EC','Paraguay':'PY','Peru':'PE','Mali':'ML','Guinea':'GN','Gabon':'GA','Togo':'TG','Liberia':'LR','Tunisia':'TN','Iran':'IR','Australia':'AU','Costa Rica':'CR','Iceland':'IS','Finland':'FI','Romania':'RO','Bulgaria':'BG','Albania':'AL','Israel':'IL','DR Congo':'CD','Burkina Faso':'BF','Armenia':'AM','Yugoslavia':'YU','Venezuela':'VE','Jamaica':'JM','Honduras':'HN','Bolivia':'BO','Uzbekistan':'UZ','Saudi Arabia':'SA','Qatar':'QA','China':'CN','Cape Verde':'CV','Trinidad and Tobago':'TT','Angola':'AO','Zambia':'ZM','Kosovo':'XK'}
DF=deck('foot');warn=[]
ballon=set()
s=L["Ballon d'Or"];i=s.index('Ballon d\'Or winners');
for row in re.split(r'\n\|-',s[i:]):
    for m in re.finditer(r"'''1st'''[^\n]*\n\|([^\n]*(?:\n\|[^\n]*)?)",row):
        x=links(m[1].split('\n')[0])
        if x: ballon.add(x[0])
def squad(y,team):
    s=L[y+' FIFA World Cup squads'];i=re.search(r'==+\s*'+team+r'\s*==+',s).end();j=s.find('\n=',i);out=set()
    for a,b in re.findall(r'\|\s*name\s*=\s*(?:\{\{sortname\|([^}]*)\}\}|\[\[([^\]|]+))',s[i:j]):
        if b: out.add(b)
        else:
            p=a.split('|');n=p[0]+' '+p[1]
            for k,x in enumerate(p[2:],2):
                if x.startswith('dab='): n+=f' ({x[4:]})'
                elif k==2 and x and '=' not in x:n=x
            out.add(n)
    return out
wc={'1998':squad('1998','France'),'2018':squad('2018','France'),'2022':squad('2022','Argentina')}
s=L['List of FIFA World Cup winning players'];s=s[s.index('Players who have won the World Cup'):]
wcw=set()
for row in re.split(r'\n\|-',s):
    m=re.search(r'!\s*scope="?row"?[^\n]*',row)
    if m:
        l=links(m[0]) 
        if l: wcw.add(l[0])
        else:
            a=re.search(r'sortname\|([^|}]+)\|([^|}]+)(?:\|([^|}=]*))?',m[0])
            if a: wcw.add(a[3] or a[1]+' '+a[2])
e84=None
def allsquad(k,team='France'):
    s=L[k];i=re.search(r'==+\s*'+team+r'\s*==+',s).end();j=s.find('\n=',i)
    return set(links(s[i:j]))|{a+' '+b for a,b in re.findall(r'sortname\|([^|}]+)\|([^|}]+)',s[i:j])}
euro=allsquad('UEFA Euro 1984 squads')|allsquad('UEFA Euro 2000 squads')
used=collections.Counter()
for r in sorted(S['F'],key=lambda r:-int(r['sl'])):
    s=ibf.get(r['t'],'')
    if 'football biography' not in s.lower(): warn.append(('pas d’infobox foot',r['t']));continue
    clubs=[]
    for n,v in re.findall(r'\|[ \t]*clubs(\d+)[ \t]*=[ \t]*((?:\[\[[^\]]*\]\]|\{\{(?:[^{}]|\{\{[^{}]*\}\})*\}\}|[^|\n])*)',s): clubs+=links(v)
    cl={k for k,rx in CLUBS.items() for c in clubs if re.fullmatch(rx,c)}
    nats=[]
    for n,v in re.findall(r'\|[ \t]*national_?team(\d+)[ \t]*=[ \t]*([^\n]*)',s):
        if re.search(r'under|U-?\d\d|U\d\d|Olympic|youth| B\b|amateur|\bXI\b',v,re.I): continue
        m=re.search(r'\[\[([^\]|]*?) (?:men\'s )?national (?:association )?(?:football|soccer) team',v) or re.search(r'fb\|([A-Z]{3})',v)
        if m: nats.append(m[1])
    z=None
    zs={NAT[a] for a in nats if a in NAT}
    if zs: z=[NAT[a] for a in nats if a in NAT][-1]
    if not z: z=(r['sp'] or r['nat']).split(' ')[0]; z={'GB':'?'}.get(z,z); warn.append(('nat wikidata',r['t'],nats,z))
    d=DF.get(r['q'])
    nom=d['nom'] if d else strip(r['fr'] or r['t'])
    y=d['an'] if d else int(r['y'])
    if used[norm(nom)]: nom+=f' ({y})'
    used[norm(nom)]+=1
    pos=field(s,'position').lower()
    if r['t'] in ('Julio Iglesias','Ahmed Ben Bella'): continue # connus pour autre chose
    add(nom,r['sl'],'footballeur',[strip(r['t'])],t=r['t'],qid=r['q'],zs=zs,cl=cl,clubs=clubs,z=z,y=y,
        gk='goalkeeper' in pos,df=bool(re.search('defender|back|sweeper|libero',pos)),fw=bool(re.search('forward|striker|winger',pos)))
FB=[x for x in D if x['c']=='footballeur']
def inset(x,s): return x['t'] in s or strip(x['t']) in {strip(a) for a in s if a==x['t']}
for nm,sett in [('ballon',ballon),('98',wc['1998']),('18',wc['2018']),('22',wc['2022'])]:
    print(nm,len(sett),'hors dico:',sorted(sett-{x['t'] for x in FB}))

N={'psg':('au Paris Saint-Germain',1),'real':('au Real Madrid',1),'barca':('au FC Barcelone',1),'om':('à l’Olympique de Marseille',1),'ol':('à l’Olympique lyonnais',2),'mon':('à l’AS Monaco',2),'juv':('à la Juventus de Turin',1),'mil':('à l’AC Milan',2),'int':('à l’Inter Milan',2),'bay':('au Bayern Munich',2),'dor':('au Borussia Dortmund',2),'mu':('à Manchester United',1),'mc':('à Manchester City',2),'liv':('à Liverpool',2),'che':('à Chelsea',2),'ars':('à Arsenal',2),'tot':('à Tottenham',3),'atm':('à l’Atlético de Madrid',2),'aja':('à l’Ajax Amsterdam',2),'por':('au FC Porto',3),'ben':('au Benfica Lisbonne',3),'ase':('à l’AS Saint-Étienne',3),'bor':('aux Girondins de Bordeaux',3),'rom':('à l’AS Rome',3),'nap':('à Naples',3),'lil':('à Lille',3),'nan':('au FC Nantes',3),'val':('au Valence CF',3),'new':('à Newcastle',3)}
for k,(txt,d) in [(k,v) for k,v in N.items() if k not in ('new','val','nan','lil','bor')]: cons(f'Un footballeur qui a joué {txt} (équipe première)','footballeur',lambda x,k=k:k in x['cl'],d,'club')
cons('Un footballeur qui a joué à la fois au Real Madrid et au FC Barcelone','footballeur',lambda x:{'real','barca'}<=x['cl'],3,'club')
cons('Un footballeur qui a joué à la fois au PSG et à l’OM','footballeur',lambda x:{'psg','om'}<=x['cl'],3,'club')
for z,txt,d in [('FR','français',1),('BR','brésilien',1),('AR','argentin',1),('DE','allemand',1),('IT','italien',1),('ES','espagnol',1),('ENG','anglais',1),('NL','néerlandais',2),('PT','portugais',1),('BE','belge',2)]:
    cons(f'Un footballeur international {txt}','footballeur',lambda x,z=z:z in x['zs'],d,'nationalite')
AF={'SN','CI','CM','NG','GH','DZ','MA','EG','ML','GN','GA','TG','LR','TN','CD','BF','CV','AO','ZM'}
cons('Un footballeur qui a joué pour une sélection africaine','footballeur',lambda x:bool(x['zs']&AF),2,'continent')
cons('Un footballeur qui a remporté le Ballon d’Or','footballeur',lambda x:x['t'] in ballon,1,'palmares')
cons('Un footballeur champion du monde avec la France en 1998','footballeur',lambda x:x['t'] in wc['1998'],2,'palmares')
cons('Un footballeur champion du monde avec la France en 2018','footballeur',lambda x:x['t'] in wc['2018'],2,'palmares')
cons('Un footballeur champion du monde avec l’Argentine en 2022','footballeur',lambda x:x['t'] in wc['2022'],3,'palmares')
cons('Un footballeur qui a gagné la Coupe du monde','footballeur',lambda x:x['t'] in wcw,1,'palmares')
cons('Un footballeur champion d’Europe avec la France en 1984 ou en 2000','footballeur',lambda x:x['t'] in euro,3,'palmares')
cons('Un footballeur français qui n’a jamais joué à l’OM ni au PSG','footballeur',lambda x:x['z']=='FR' and not {'om','psg'}&x['cl'],2,'divers')
cons('Un gardien de but (football)','footballeur',lambda x:x['gk'],1,'poste')
cons('Un footballeur né avant 1950','footballeur',lambda x:x['y']<1950,2,'naissance')
cons('Un footballeur né en 2000 ou après','footballeur',lambda x:x['y']>=2000,2,'naissance')

# ================= TENNIS
ibt=json.load(open('ib_ten.json'));DT=deck('ten')
def olymp():
    pages=[f"Tennis at the {y} Summer Olympics – Men's singles" for y in (1896,1900,1904,1908,1912,1920,1924,1988,1992,1996,2000,2004,2008,2012,2016,2020,2024)]
    pg=fetch(pages,'oly_ten.json');g=set()
    for p in pages:
        v=re.search(r'\n[ \t]*\|[ \t]*gold[ \t]*=([^\n]*)',pg.get(p,''))
        l=links(v[1]) if v else []
        if l: g.add(l[0])
        else: print('or ?',p,v and v[1])
    return g
gold=olymp()
ones=set()
s=L['List of ATP number 1 ranked singles tennis players'];i=s.index('!scope="col"|Weeks');seg=s[i:s.index('\n|}',i)]
ones={a+' '+b for a,b in re.findall(r'sortname\|([^|}]+)\|([^|}]+)',seg)}
for r in S['T']:
    s=ibt.get(r['t'],'')
    plays=field(s,'plays').lower(); d=DT.get(r['q'])
    hand='L' if re.search(r'left[- ]?hand',plays) else 'R' if re.search(r'right[- ]?hand',plays) else None
    if not hand and d: hand='L' if d['info'].startswith('Gaucher') else 'R' if d['info'].startswith('Droitier') else None
    if 'tennis biography' not in s.lower() or not hand: warn.append(('tennis écarté',r['t'],plays[:40]));continue
    z=d['z'] if d else (r['sp'] or r['nat']).split(' ')[0]
    if len((r['sp'] or r['nat']).split())>1 and not d: warn.append(('tennis nat multiple',r['t'],r['sp'],r['nat'],field(s,'country')))
    res={k:field(s,a) or field(s,k) for k,a in (('frenchopenresult','french_open'),('australianopenresult','australian_open'),('wimbledonresult','wimbledon'),('usopenresult','us_open'))}
    hi=[int(a) for a in re.findall(r'No\.?\s*(?:&nbsp;)?\s*\'*(\d+)',field(s,'highestsinglesranking'))]
    nom=d['nom'] if d else strip(r['fr'] or r['t'])
    add(nom,r['sl'],'tennisman',[strip(r['t'])],t=r['t'],z=z,hand=hand,one=('one-handed' in plays) or bool(d and 'une main' in d['info']),
        w={k for k,v in res.items() if re.search(r"(?<![A-Za-z])W(?![A-Za-z])",re.sub(r'\[\[[^\]|]*\|','',v))},
        fin={k for k,v in res.items() if re.search(r"(?<![A-Za-z])(W|F)(?![A-Za-z])",re.sub(r'\[\[[^\]|]*\|','',v))},
        top10=(bool(hi) and min(hi)<=10) or bool(d and 0<d['v'].get('rang',999)<=10),
        h=(lambda m:float(m[1]) if m else None)(re.search(r'(?:m=|convert\|)?\b([12]\.\d\d)\b',field(s,'height'))),
        y=d['an'] if d else int(r['y']))
TN=[x for x in D if x['c']=='tennisman']
print('or JO hors dico',sorted(gold-{x['t'] for x in TN}));print('n°1 hors dico',sorted(ones-{x['t'] for x in TN}-{x['n'] for x in TN}))
# recoupement : vainqueurs de Grand Chelem (infobox) contre les listes officielles
for key,lst in [('frenchopenresult',"List of French Open men's singles champions"),('wimbledonresult',"List of Wimbledon gentlemen's singles champions"),('usopenresult',"List of US Open men's singles champions"),('australianopenresult',"List of Australian Open men's singles champions")]:
    s=L[lst];champs=set()
    for a in re.findall(r'\{\{flag ?athlete\|((?:[^{}]|\{\{[^{}]*\}\})*)\}\}',s): champs|=set(links(a))|{x+' '+y for x,y in re.findall(r'sortname\|([^|}]+)\|([^|}]+)',a)}
    champs|=set(re.findall(r'flagicon[^}]*\}\}\s*\'*\[\[([^\]|]+)',s))
    mine={x['t'] for x in TN if key in x['w']}
    print(key,len(mine),'infobox non liste:',sorted(mine-champs-{strip(c) for c in champs}),'| liste non infobox:',sorted((champs&{x['t'] for x in TN})-mine))
def t(txt,pred,d,m,mini=6): cons(txt,'tennisman',pred,d,m,mini)
for k,txt,d in [('frenchopenresult','Roland-Garros',1),('wimbledonresult','Wimbledon',1),('usopenresult','l’US Open',2),('australianopenresult','l’Open d’Australie',2)]:
    t(f'Un tennisman vainqueur de {txt} en simple',lambda x,k=k:k in x['w'],d,'tournoi')
    t(f'Un tennisman qui a joué au moins une finale en simple à {txt}'.replace('à l’US','à l’US').replace('à l’Open','à l’Open'),lambda x,k=k:k in x['fin'],d,'finale') if k in ('frenchopenresult','wimbledonresult') else None
t('Un tennisman vainqueur d’au moins un tournoi du Grand Chelem en simple',lambda x:bool(x['w']),1,'palmares')
t('Un tennisman vainqueur d’au moins deux tournois du Grand Chelem différents en simple',lambda x:len(x['w'])>=2,2,'palmares')
t('Un tennisman qui a été numéro 1 mondial au classement ATP en simple',lambda x:x['t'] in ones or x['n'] in ones,1,'rang')
t('Un tennisman qui a fait partie des 10 meilleurs mondiaux en simple',lambda x:x['top10'],1,'rang')
t('Un tennisman champion olympique en simple',lambda x:x['t'] in gold,3,'jo')
t('Un tennisman gaucher',lambda x:x['hand']=='L',1,'jeu')
t('Un tennisman français gaucher',lambda x:x['hand']=='L' and x['z']=='FR',3,'jeu')
t('Un tennisman français',lambda x:x['z']=='FR',1,'nationalite')
for z,txt,d in [('US','américain',1),('ES','espagnol',1),('AU','australien',2),('DE','allemand',2)]:
    t(f'Un tennisman {txt}',lambda x,z=z:x['z']==z,d,'nationalite')
t('Un tennisman né avant 1960',lambda x:x['y']<1960,2,'naissance')
t('Un tennisman né en 2000 ou après',lambda x:x['y']>=2000,3,'naissance')
for l,d in [('R',2),('J',2),('M',2)]: t(f'Un tennisman dont le prénom commence par {l}',lambda x,l=l:norm(x['n'])[0]==l.lower(),d,'lettre')

# ================= F1
f1sl={}
for r in [l.split('\t') for l in open('f1.tsv').read().split('\n')[1:] if l]:
    q=r[0].strip('<>').split('/')[-1];fr=re.sub(r'^"|"@\w+$','',r[2]) if len(r)>2 else '';t_=re.sub(r'^"|"@\w+$','',r[3]) if len(r)>3 else ''
    for n in (fr,strip(t_)):
        if n: f1sl.setdefault(norm(n),(int(r[1]),fr,strip(t_)))
DF1=deck('f1');dn={norm(x['nom']):x for x in DF1.values()}
CO={'united-kingdom':'GB','france':'FR','italy':'IT','germany':'DE','brazil':'BR','united-states-of-america':'US','finland':'FI','spain':'ES','austria':'AT','australia':'AU'}
miss=[]
for did in F1['sel']:
    y=F1['Y'][did];v=F1P[did];name=y['name']
    name_={'Nino Farina':'Giuseppe Farina','Guanyu Zhou':'Zhou Guanyu'}.get(name,name)
    w=f1sl.get(norm(name_)) or f1sl.get(norm(name)) or f1sl.get(norm(y.get('firstName','')+' '+y.get('lastName','')))
    d=dn.get(norm(name))
    if not w and d: w=(d['v'].get('celebrite',20),d['nom'],name)
    if not w: miss.append(name);w=(12,name,name)
    add(d['nom'] if d else (w[1] or name),w[0],'pilote',[name],first=y.get('firstName',name),z=y.get('nationalityCountryId'),
        v=v,y=int(y['dateOfBirth'][:4]))
print('pilotes sans Wikidata',len(miss),miss)
def f(txt,pred,d,m,mini=6): cons(txt,'pilote',pred,d,m,mini)
f('Un pilote champion du monde de Formule 1',lambda x:x['v']['titles'],1,'titre')
f('Un pilote champion du monde de F1 au moins deux fois',lambda x:x['v']['titles']>=2,2,'titre')
f('Un pilote qui a gagné au moins un Grand Prix de Formule 1',lambda x:x['v']['win'],1,'victoires')
f('Un pilote de F1 qui a gagné au moins 10 Grands Prix',lambda x:x['v']['win']>=10,1,'victoires')
f('Un pilote de F1 monté sur un podium mais qui n’a jamais gagné de Grand Prix',lambda x:x['v']['pod'] and not x['v']['win'],3,'victoires')
f('Un pilote de F1 qui n’a jamais fini sur un podium',lambda x:not x['v']['pod'],3,'victoires')
f('Un pilote qui a signé au moins une pole position en F1',lambda x:x['v']['pole'],2,'pole')
for k,txt,d in [('ferrari','Ferrari',1),('mclaren','McLaren',1),('williams','Williams',2),('mercedes','Mercedes',2),('renault','Renault',2),('lotus','Lotus (1958-1994)',3),('red-bull','Red Bull',2),('benetton','Benetton',3),('ligier','Ligier',3),('brabham','Brabham',3)]:
    f(f'Un pilote qui a couru en F1 pour {txt}',lambda x,k=k:k in x['v']['teams'],d,'ecurie')
for z,txt,d in [('france','français',1),('united-kingdom','britannique',1),('italy','italien',2),('germany','allemand',2),('brazil','brésilien',2)]:
    f(f'Un pilote de F1 {txt}',lambda x,z=z:x['z']==z,d,'nationalite')
f('Un pilote français vainqueur d’un Grand Prix de F1',lambda x:x['z']=='france' and x['v']['win'],2,'victoires')
f('Un pilote au départ d’au moins un Grand Prix de la saison 2026',lambda x:2026 in x['v']['years'],1,'saison')
f('Un pilote qui a couru en F1 dans les années 1950',lambda x:any(a<1960 for a in x['v']['years']),3,'saison')
f('Un pilote de F1 dont le prénom commence par J',lambda x:norm(x['first']).startswith('j'),2,'lettre')

# ================= NBA
import csv
B='/tmp/w/src/bas/bbr/Data/'
def cr(f): return list(csv.DictReader(open(B+f,encoding='utf-8-sig')))
INFO={r['player_id']:r for r in cr('Player Career Info.csv')}
teams=collections.defaultdict(set);pts=collections.Counter()
FR={'ATL':'ATL','STL':'ATL','MLH':'ATL','TRI':'ATL','BOS':'BOS','BRK':'BKN','NJN':'BKN','NYN':'BKN','CHI':'CHI','CLE':'CLE','DAL':'DAL','DEN':'DEN','DET':'DET','FTW':'DET','GSW':'GSW','PHW':'GSW','SFW':'GSW','HOU':'HOU','SDR':'HOU','IND':'IND','LAC':'LAC','SDC':'LAC','BUF':'LAC','LAL':'LAL','MNL':'LAL','MEM':'MEM','VAN':'MEM','MIA':'MIA','MIL':'MIL','MIN':'MIN','NOP':'NOP','NOH':'NOP','NOK':'NOP','NYK':'NYK','OKC':'OKC','SEA':'OKC','ORL':'ORL','PHI':'PHI','SYR':'PHI','PHO':'PHX','POR':'POR','SAC':'SAC','KCK':'SAC','KCO':'SAC','CIN':'SAC','ROC':'SAC','SAS':'SAS','TOR':'TOR','UTA':'UTA','NOJ':'UTA','WAS':'WAS','WSB':'WAS','CAP':'WAS','BAL':'WAS','CHZ':'WAS','CHP':'WAS'}
for r in cr('Player Totals.csv'):
    if r['lg'] not in('NBA','BAA'):continue
    p=r['player_id']
    if not re.fullmatch(r'\dTM|TOT',r['team']): teams[p].add(FR.get(r['team'],r['team']))
    else: continue
# points : une ligne par saison (ligne cumulée si transfert)
ps={}
for r in cr('Player Totals.csv'):
    if r['lg'] in('NBA','BAA') and r['pts'] not in('NA',''):
        k=(r['player_id'],r['season']); ps[k]=max(ps.get(k,0),int(float(r['pts'])))
for (p,_),v in ps.items(): pts[p]+=v
allstar={r['player_id'] for r in cr('All-Star Selections.csv') if r['lg']=='NBA'}
mvp={r['player_id'] for r in cr('Player Award Shares.csv') if r['award']=='nba mvp' and r['winner']=='TRUE'}
first={r['player_id'] for r in cr('Draft Pick History.csv') if r['overall_pick']=='1' and r['lg'] in('NBA','BAA')}
wd=json.load(open('/tmp/w/src/bas/wd.json'))
q2id={v['i'].rsplit('/',1)[-1]:k for k,v in wd.items()}
for l in open('bas.tsv').read().split('\n')[1:]:
    a=l.split('\t')
    if len(a)>4: q2id.setdefault(a[0].strip('<>').split('/')[-1],a[4].strip('"').split('/')[-1])
byname=collections.defaultdict(list)
for p,r in INFO.items():
    if p in teams: byname[norm(r['player'])].append(p)
frn=json.load(open('fr_nba.json'));frnorm={norm(strip(x)) for x in frn}
ibb=json.load(open('ib_bas.json'));DB=deck('bas');used=set()
for r in sorted(S['B'],key=lambda r:-int(r['sl'])):
    p=q2id.get(r['q'])
    if p not in teams:
        c=byname.get(norm(strip(r['t'])))or byname.get(norm(r['fr']))
        p=c[0] if c and len(c)==1 else None
    if not p: warn.append(('NBA non trouvé',r['t']));continue
    if p in used: continue
    used.add(p);i=INFO[p];s=ibb.get(r['t'],'')
    d=DB.get(r['q']);nom=d['nom'] if d else strip(r['fr'] or r['t'])
    j=s.find('highlights');hl=s[j:j+5000] if j>=0 else ''
    hl=re.split(r'As (?:an? )?(?:assistant|head)? ?(?:coach|executive)',hl,flags=re.I)[0]
    hl=hl.split('\n}}')[0]
    champ=bool(re.search(r'(?<![WA])NBA[ &nbsp;]*[Cc]hamp|List of NBA champions\|NBA champion',hl))
    ht=float(i['ht_in_in'])*2.54
    isfr=norm(strip(r['t'])) in frnorm or norm(i['player']) in frnorm or norm(nom) in frnorm
    add(nom,r['sl'],'basketteur',[strip(r['t']),i['player']],teams=teams[p],ht=ht,champ=champ,mvp=p in mvp,allstar=p in allstar,first=p in first,
        pts=pts[p],fr=isfr,pos=i['pos'],y=int(i['birth_date'][:4]) if i['birth_date'][:4].isdigit() else int(r['y']),dk=d,t=r['t'])
BK=[x for x in D if x['c']=='basketteur']
print('français NBA hors dico',[n for n in frn if norm(strip(n)) not in {norm(strip(x['t'])) for x in BK}|{norm(x['n']) for x in BK}])
for x in BK:
    d=x['dk']
    # le paquet basket compte à tort un titre à Patrick Ewing : on garde l’infobox
    if d and (bool(d['v'].get('titres'))!=x['champ'] or bool(d['v'].get('mvp'))!=x['mvp']): print('écart deck NBA',x['n'],d['v'].get('titres'),x['champ'],d['v'].get('mvp'),x['mvp'])
def b(txt,pred,d,m,mini=6): cons(txt,'basketteur',pred,d,m,mini)
b('Un joueur NBA qui mesure plus de 2,10 m',lambda x:x['ht']>210,1,'taille')
b('Un joueur NBA qui mesure moins de 1,90 m',lambda x:x['ht']<190,2,'taille')
b('Un joueur qui a été élu MVP de la saison NBA',lambda x:x['mvp'],1,'palmares')
b('Un joueur qui a été champion NBA',lambda x:x['champ'],1,'palmares')
b('Un joueur choisi n° 1 de la draft NBA',lambda x:x['first'],2,'palmares')
b('Un joueur NBA sélectionné au moins une fois au All-Star Game',lambda x:x['allstar'],1,'palmares')
b('Un joueur NBA jamais sélectionné au All-Star Game',lambda x:not x['allstar'],2,'palmares')
b('Un joueur NBA qui a marqué plus de 20 000 points en saison régulière',lambda x:x['pts']>20000,2,'stat')
b('Un basketteur français qui a joué en NBA',lambda x:x['fr'],1,'nba-fr')
for k,txt,d in [('LAL','les Lakers',1),('CHI','les Chicago Bulls',1),('BOS','les Boston Celtics',2),('MIA','le Miami Heat',2),('GSW','les Golden State Warriors',2),('NYK','les New York Knicks',2),('SAS','les San Antonio Spurs',2),('CLE','les Cleveland Cavaliers',3),('PHI','les Philadelphia 76ers',3),('PHX','les Phoenix Suns',3),('HOU','les Houston Rockets',3),('DAL','les Dallas Mavericks',3)]:
    b(f'Un joueur NBA qui a joué pour {txt}',lambda x,k=k:k in x['teams'],d,'equipe')
b('Un joueur NBA né avant 1960',lambda x:x['y']<1960,3,'naissance')
b('Un joueur NBA né en 2000 ou après',lambda x:x['y']>=2000,2,'naissance')

# ================= ÉQUIPES NBA
champs=L['List of NBA champions']
T30='''ATL;Atlanta Hawks;E;a|BOS;Boston Celtics;E;|BKN;Brooklyn Nets;E;y|CHA;Charlotte Hornets;E;a|CHI;Chicago Bulls;E;a|CLE;Cleveland Cavaliers;E;|DAL;Dallas Mavericks;W;t|DEN;Denver Nuggets;W;|DET;Detroit Pistons;E;|GSW;Golden State Warriors;W;c|HOU;Houston Rockets;W;t|IND;Indiana Pacers;E;|LAC;Los Angeles Clippers;W;c|LAL;Los Angeles Lakers;W;c|MEM;Memphis Grizzlies;W;a|MIA;Miami Heat;E;f|MIL;Milwaukee Bucks;E;a|MIN;Minnesota Timberwolves;W;a|NOP;New Orleans Pelicans;W;a|NYK;New York Knicks;E;y|OKC;Oklahoma City Thunder;W;|ORL;Orlando Magic;E;f|PHI;Philadelphia 76ers;E;|PHX;Phoenix Suns;W;|POR;Portland Trail Blazers;W;|SAC;Sacramento Kings;W;c|SAS;San Antonio Spurs;W;t|TOR;Toronto Raptors;E;a k|UTA;Utah Jazz;W;|WAS;Washington Wizards;E;'''
sl=sparql('SELECT ?n ?sl WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?sl }'%' '.join(f'"{r.split(";")[1]}"@en' for r in T30.split('|')),'nbat.json')
sl={r['n']:r['sl'] for r in sl}
nbaw={}
for name in (r.split(';')[1] for r in T30.split('|')):
    m=re.search(r'\n\|[^\n|]*\|?\s*\[\['+name+r'(?:\|[^\]]*)?\]\](?:\{\{efn.{0,200}?\}\})?\s*\|\|\s*(\d+)\s*\|\|',champs,re.S)
    if m: nbaw[name]=int(m[1])
print('NBA titres',nbaw)
for r in T30.split('|'):
    k,n,conf,tg=r.split(';')
    add(n,sl.get(n,50),'équipe NBA',[n.rsplit(' ',1)[-1],n.rsplit(' ',1)[0]] if n!='Portland Trail Blazers' else ['Blazers','Portland'],k=k,conf=conf,tg=tg.split(),tit=nbaw.get(n,0))
def nt(txt,pred,d,m): cons(txt,'équipe NBA',pred,d,m)
nt('Une équipe NBA championne au moins trois fois',lambda x:x['tit']>=3,2,'palmares')
nt('Une équipe NBA qui n’a jamais été championne',lambda x:not x['tit'],2,'palmares')
nt('Une équipe NBA de la conférence Ouest',lambda x:x['conf']=='W',2,'geo')
nt('Une équipe NBA de la conférence Est',lambda x:x['conf']=='E',2,'geo')
nt('Une équipe NBA dont le nom désigne un animal',lambda x:'a' in x['tg'],2,'nom')

# ================= ÉCURIES
def cons_std():
    T=collections.Counter()
    for y in range(1958,2027):
        t_=f1get(f'seasons/{y}/constructor-standings.yml')
        m=re.search(r'position: 1\b.*?constructorId: ([\w-]+)',t_,re.S)
        if m: T[m[1]]+=1
        else: print('pas de classement',y)
    return T
CT=cons_std()
EC=[c for c,k in F1['K'].items() if F1C[c]['win'] and c not in ('kurtis-kraft','kuzma','watson','epperly') or 2026 in F1C[c]['years'] or c in ('ligier','arrows','minardi','toyota','jaguar','prost','bar','tyrrell','lola','march','shadow','sauber','haas','porsche','ags','osella','toleman')]
EN={'lotus-f1':'Lotus F1 Team','lotus':'Lotus','racing-bulls':'Racing Bulls','brawn':'Brawn GP','bar':'BAR','red-bull':'Red Bull','ats-wheels':'ATS'}
q=sparql('SELECT ?n ?sl WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?sl }'%' '.join(f'"{n}"@en' for n in ['Scuderia Ferrari','McLaren','Williams Racing','Mercedes-Benz in Formula One','Red Bull Racing','Renault in Formula One','Team Lotus','Benetton Formula','Brabham','Tyrrell Racing','Ligier','Alpine F1 Team','Aston Martin in Formula One','Haas F1 Team','Sauber Motorsport','Scuderia Toro Rosso','Scuderia AlphaTauri','Racing Bulls','Racing Point F1 Team','Force India','Jordan Grand Prix','Brawn GP','BRM','Cooper Car Company','Vanwall','Matra','Honda in Formula One','BMW in Formula One','Toyota Racing','Jaguar Racing','Minardi','Arrows Grand Prix International','Prost Grand Prix','Lotus F1 Team','Audi in Formula One','Cadillac in Formula One','Maserati in motorsport','Porsche in Formula One','March Engineering','Shadow Racing Cars']),'ecu.json')
q={norm(r['n']):int(r['sl']) for r in q}
for c in EC:
    k=F1['K'][c];n=EN.get(c,k['name'])
    cand=[v for a,v in q.items() if a.startswith(norm(k['name'])) or norm(k['name']) in a.split() or a.endswith(norm(k['name']))]
    add(n,max(cand) if cand else 12,'écurie de F1',[k.get('fullName','')] if c!='lotus' else ['Team Lotus'],id=c,z=k.get('countryId'),win=F1C[c]['win'],tit=CT[c],y=F1C[c]['years'])
def ec(txt,pred,d,m): cons(txt,'écurie de F1',pred,d,m,maxf=.7)
ec('Une écurie de F1 championne du monde des constructeurs',lambda x:x['tit'],1,'titre')
ec('Une écurie qui a gagné un Grand Prix mais jamais le titre constructeurs',lambda x:x['win'] and not x['tit'],3,'titre')
ec('Une écurie de F1 engagée en 2026',lambda x:2026 in x['y'],1,'saison')
ec('Une écurie qui a gagné au moins 10 Grands Prix de F1',lambda x:x['win']>=10,2,'victoires')
ec('Une écurie de F1 de nationalité britannique',lambda x:x['z']=='united-kingdom',2,'ecurie-pays')

exec(open('/tmp/w/build/fus_sp2.py').read())
