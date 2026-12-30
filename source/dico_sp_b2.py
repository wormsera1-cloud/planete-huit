# ================= BASKET (bbr) , TENNIS (TML), F1 (F1DB)
def keep(x,**k):
    "reprend une entrée de l'ancien générateur"
    e=dict(x,al=list(x.get('al',[])),**k);D.append(e);return e
B='/tmp/w/src/bas/bbr/Data/'
def cr(f): return list(csv.DictReader(open(B+f,encoding='utf-8-sig')))
INFO={r['player_id']:r for r in cr('Player Career Info.csv')}
TM={'ATL':'ATL','STL':'ATL','MLH':'ATL','TRI':'ATL','BOS':'BOS','BRK':'BKN','NJN':'BKN','NYN':'BKN','CHI':'CHI','CLE':'CLE','DAL':'DAL','DEN':'DEN','DET':'DET','FTW':'DET','GSW':'GSW','PHW':'GSW','SFW':'GSW','HOU':'HOU','SDR':'HOU','IND':'IND','LAC':'LAC','SDC':'LAC','BUF':'LAC','LAL':'LAL','MNL':'LAL','MEM':'MEM','VAN':'MEM','MIA':'MIA','MIL':'MIL','MIN':'MIN','NOP':'NOP','NOH':'NOP','NOK':'NOP','NYK':'NYK','OKC':'OKC','SEA':'OKC','ORL':'ORL','PHI':'PHI','SYR':'PHI','PHO':'PHX','POR':'POR','SAC':'SAC','KCK':'SAC','KCO':'SAC','CIN':'SAC','ROC':'SAC','SAS':'SAS','TOR':'TOR','UTA':'UTA','NOJ':'UTA','WAS':'WAS','WSB':'WAS','CAP':'WAS','BAL':'WAS','CHZ':'WAS','CHP':'WAS','CHH':'CHA','CHA':'CHA','CHO':'CHA'}
rows=collections.defaultdict(list);ps={}
for r in cr('Player Totals.csv'):
    if r['lg'] not in('NBA','BAA'): continue
    k=(r['player_id'],int(r['season']))
    if not re.fullmatch(r'\dTM|TOT',r['team']): rows[k].append(TM.get(r['team'],r['team']))
    if r['pts'] not in('NA',''): ps[k]=max(ps.get(k,0),int(float(r['pts'])))
teams=collections.defaultdict(set);seas=collections.defaultdict(set);pts=collections.Counter()
for (p,y),t in rows.items(): teams[p]|=set(t);seas[p].add(y)
for (p,_),v in ps.items(): pts[p]+=v
# champions : liste « List of NBA champions » (cache de l'ancien générateur)
full={'Atlanta Hawks':'ATL','St. Louis Hawks':'ATL','Boston Celtics':'BOS','Chicago Bulls':'CHI','Cleveland Cavaliers':'CLE','Dallas Mavericks':'DAL','Denver Nuggets':'DEN','Detroit Pistons':'DET','Golden State Warriors':'GSW','Philadelphia Warriors':'GSW','Houston Rockets':'HOU','Los Angeles Lakers':'LAL','Minneapolis Lakers':'LAL','Miami Heat':'MIA','Milwaukee Bucks':'MIL','New York Knicks':'NYK','Oklahoma City Thunder':'OKC','Seattle SuperSonics':'OKC','Philadelphia 76ers':'PHI','Syracuse Nationals':'PHI','Portland Trail Blazers':'POR','Sacramento Kings':'SAC','Rochester Royals':'SAC','San Antonio Spurs':'SAS','Toronto Raptors':'TOR','Washington Bullets':'WAS','Baltimore Bullets':'BALT'}
champfile={1947:'GSW',1948:'BALT',1949:'LAL',1950:'LAL',1951:'SAC',1952:'LAL',1953:'LAL',1954:'LAL',1955:'PHI',1956:'GSW',1957:'BOS',1958:'ATL',1959:'BOS',1960:'BOS',1961:'BOS',1962:'BOS',1963:'BOS',1964:'BOS',1965:'BOS',1966:'BOS',1967:'PHI',1968:'BOS',1969:'BOS',1970:'NYK',1971:'MIL',1972:'LAL',1973:'NYK',1974:'BOS',1975:'GSW',1976:'BOS',1977:'POR',1978:'WAS',1979:'OKC',1980:'LAL',1981:'BOS',1982:'LAL',1983:'PHI',1984:'BOS',1985:'LAL',1986:'BOS',1987:'LAL',1988:'LAL',1989:'DET',1990:'DET',1991:'CHI',1992:'CHI',1993:'CHI',1994:'HOU',1995:'HOU',1996:'CHI',1997:'CHI',1998:'CHI',1999:'SAS',2000:'LAL',2001:'LAL',2002:'LAL',2003:'SAS',2004:'DET',2005:'SAS',2006:'MIA',2007:'SAS',2008:'BOS',2009:'LAL',2010:'LAL',2011:'DAL',2012:'MIA',2013:'MIA',2014:'SAS',2015:'GSW',2016:'CLE',2017:'GSW',2018:'GSW',2019:'TOR',2020:'LAL',2021:'MIL',2022:'GSW',2023:'DEN',2024:'BOS',2025:'OKC',2026:'NYK'}
# recoupement avec « List of NBA champions » (cache de l'ancien générateur) : vainqueur = équipe en gras
CH={}
for row in re.split(r'\n\|-',g['L']['List of NBA champions']):
    y=re.search(r'\{\{nbafy\|(\d{4})',row);w=re.search(r"''''{0,2}\[\[[^\]|]*\|([^\]]+)\]\]",row)
    if y and w and w[1] in full: CH[int(y[1])]=full[w[1]]
bad=[(y,champfile.get(y),CH[y]) for y in CH if champfile.get(y)!=CH[y] and champfile.get(y)!='BALT']
print('champions NBA recoupés :',len(CH),'écarts',bad)
oldB={x['bid']:x for x in g['D'] if x['c']=='basketteur'}
def champion(p):
    for y in seas[p]:
        t=rows[p,y]
        if champfile.get(y) in (t[:1]+t[-1:]): return True
    return bool(p in oldB and oldB[p]['champ'])
allstar={r['player_id'] for r in cr('All-Star Selections.csv') if r['lg']=='NBA'}
mvp={r['player_id'] for r in cr('Player Award Shares.csv') if r['award']=='nba mvp' and r['winner']=='TRUE'}
first={r['player_id'] for r in cr('Draft Pick History.csv') if r['overall_pick']=='1' and r['lg'] in('NBA','BAA')}
wdb={}
for r in loadr('bas_ids.json'):
    pid=r['id'].split('/')[-1].replace('.html','')
    if pid not in wdb or int(r['s'])>int(wdb[pid]['s']): wdb[pid]=r
frids={r['id'].split('/')[-1].replace('.html','') for r in loadr('bas_fr.json')}
frnames={norm(re.sub(r'\s*\(.*\)$','',x)) for x in g['frn']}
ALB={'Michael Jordan':['MJ','Air Jordan'],'LeBron James':['King James'],'Kobe Bryant':['Kobe','Black Mamba'],'Shaquille O’Neal':['Shaq'],"Shaquille O'Neal":['Shaq'],'Magic Johnson':['Earvin Johnson'],'Stephen Curry':['Steph Curry'],'Giánnis Antetokoúnmpo':['Giannis'],'Giannis Antetokounmpo':['The Greek Freak'],'Victor Wembanyama':['Wemby'],'Kareem Abdul-Jabbar':['Lew Alcindor'],'Allen Iverson':['AI'],'Kevin Durant':['KD'],'Dirk Nowitzki':['Dirk'],'Anthony Davis':['AD'],'Joel Embiid':['Jojo'],'Nikola Jokić':['Joker']}
for p in teams:
    i=INFO.get(p)
    if not i: continue
    w=wdb.get(p)
    isfr=p in frids or norm(i['player']) in frnames
    if not(len(seas[p])>=5 or max(seas[p])>=2000 or isfr or p in oldB): continue
    o=oldB.get(p)
    n=o['n'] if o else ((w.get('fr') or w.get('mul') or w.get('en')) if w else '') or i['player']
    n=re.sub(r'\s*\(.*\)$','',n)
    if not latin(n): n=i['player']
    al=[i['player']]+ALB.get(n,[])
    if o: al+=o.get('al',[])
    ht=float(i['ht_in_in'])*2.54 if i['ht_in_in'] not in('','NA') else 200
    by=int(i['birth_date'][:4]) if i['birth_date'][:4].isdigit() else 0
    add('basketteur',n,max(int(w['s']) if w else 6,o['p'] if o else 0),[a for a in al if norm(a)!=norm(n)],bid=p,teams=teams[p],ht=ht,champ=champion(p),mvp=p in mvp,allstar=p in allstar,first=p in first,pts=pts[p],fr=isfr,y=by)
BK=[x for x in D if x['c']=='basketteur']
print('basketteurs',len(BK),'français',sum(x['fr'] for x in BK),'champions',sum(x['champ'] for x in BK))
def b(t,pred,d,mini=6): cons(t,'basketteur',pred,d,mini)
b('Un joueur NBA qui mesure plus de 2,10 m',lambda x:x['ht']>210,1)
b('Un joueur NBA qui mesure moins de 1,90 m',lambda x:x['ht']<190,2)
b('Un joueur qui a été élu MVP de la saison NBA',lambda x:x['mvp'],1)
b('Un joueur qui a été champion NBA',lambda x:x['champ'],1)
b('Un joueur choisi n° 1 de la draft NBA',lambda x:x['first'],2)
b('Un joueur NBA sélectionné au moins une fois au All-Star Game',lambda x:x['allstar'],1)
b('Un joueur NBA jamais sélectionné au All-Star Game',lambda x:not x['allstar'],2)
b('Un joueur NBA qui a marqué plus de 20 000 points en saison régulière',lambda x:x['pts']>20000,2)
b('Un basketteur français qui a joué en NBA',lambda x:x['fr'],1)
for k,txt,d in [('LAL','les Lakers',1),('CHI','les Chicago Bulls',1),('BOS','les Boston Celtics',2),('MIA','le Miami Heat',2),('GSW','les Golden State Warriors',2),('NYK','les New York Knicks',2),('SAS','les San Antonio Spurs',2),('CLE','les Cleveland Cavaliers',3),('PHI','les Philadelphia 76ers',3),('PHX','les Phoenix Suns',3),('HOU','les Houston Rockets',3),('DAL','les Dallas Mavericks',3),('MIL','les Milwaukee Bucks',3),('OKC','le Thunder d’Oklahoma City (ou les Seattle SuperSonics)',3),('DEN','les Denver Nuggets',3),('TOR','les Toronto Raptors',3),('ORL','l’Orlando Magic',3)]:
    b(f'Un joueur NBA qui a joué pour {txt}',lambda x,k=k:k in x['teams'],d)
b('Un joueur NBA né avant 1960',lambda x:0<x['y']<1960,3)
b('Un joueur NBA né en 2000 ou après',lambda x:x['y']>=2000,2)
# ================= TENNIS
TC=json.load(open(RAW+'ten_cand.json'))
atp={}
for r in loadr('ten_atp_*.json'):
    k=r['id'].upper()
    if k not in atp or int(r['s'])>int(atp[k]['s']): atp[k]=r
base={r['id']:r for r in csv.DictReader(open('/tmp/w/src/ten/raw/ATP_Database.csv',encoding='latin-1'))}
IOC={'FRA':'FR','USA':'US','ESP':'ES','AUS':'AU','GER':'DE','FRG':'DE','ITA':'IT','ARG':'AR','SWE':'SE','GBR':'GB','RUS':'RU','SUI':'CH','SRB':'RS','CZE':'CZ','BRA':'BR','BEL':'BE','CRO':'HR','AUT':'AT','CAN':'CA','JPN':'JP','CHI':'CL','NED':'NL','POL':'PL','GRE':'GR','NOR':'NO','DEN':'DK','BUL':'BG','ROU':'RO','RSA':'ZA','ECU':'EC','CHN':'CN','KOR':'KR','SVK':'SK','SLO':'SI','UKR':'UA','MEX':'MX','PER':'PE','COL':'CO','URU':'UY','PAR':'PY','IND':'IN','HUN':'HU','ISR':'IL','FIN':'FI','POR':'PT','NZL':'NZ','MAR':'MA','CYP':'CY','BIH':'BA','GEO':'GE','LAT':'LV','LTU':'LT','EST':'EE','KAZ':'KZ','BLR':'BY','MDA':'MD','THA':'TH','TPE':'TW','ZIM':'ZW','HAI':'HT','EGY':'EG','NGR':'NG','TUN':'TN','ALG':'DZ','MON':'MC','LUX':'LU','IRL':'IE','PAK':'PK','PHI':'PH','INA':'ID','IRI':'IR','VEN':'VE','BOL':'BO','DOM':'DO','UZB':'UZ','ARM':'AM','URS':'SU','YUG':'YU','TCH':'CS','BAH':'BS','BAR':'BB','JAM':'JM','PUR':'PR','HKG':'HK','MAS':'MY','LIB':'LB','KUW':'KW','QAT':'QA','CRC':'CR','GUA':'GT','ESA':'SV','PAN':'PA','CUB':'CU','BEN':'BJ','SEN':'SN','CIV':'CI','CMR':'CM','KEN':'KE','GHA':'GH'}
def key(s): return ' '.join(sorted(norm(s).split()))
oldT={}
for x in g['D']:
    if x['c']=='tennisman':
        for a in [x['n'],x.get('t','')]+x.get('al',[]):
            if a: oldT[key(re.sub(r'\s*\(.*\)$','',a))]=x
ones=g['ones'];gold=g['gold'];ones_k={key(a) for a in ones};gold_k={key(re.sub(r'\s*\(.*\)$','',a)) for a in gold}
ALT={'Jo-Wilfried Tsonga':['Tsonga','Jo'],'Gaël Monfils':['La Monf'],'Rafael Nadal':['Rafa'],'Novak Djokovic':['Nole','Djoko'],'Roger Federer':['Rodgeur'],'Carlos Alcaraz':['Carlitos'],'Yannick Noah':['Noah']}
used=set();seen=set()
for i,d in TC.items():
    w=atp.get(i.upper())
    o=oldT.get(key(d['nom'])) or (oldT.get(key(w.get('en') or w.get('mul') or '')) if w else None)
    if o and id(o) in used: o=None
    if o: used.add(id(o))
    n=o['n'] if o else ((w.get('fr') or w.get('mul') or w.get('en')) if w else None) or d['nom']
    n=re.sub(r'\s*\(.*\)$','',n)
    if not latin(n): n=d['nom']
    if norm(n) in seen: continue
    seen.add(norm(n))
    bd=(base.get(i,{}).get('birthdate') or '')
    y=o['y'] if o else int(w['y']) if w and w.get('y') else int(bd[:4]) if bd[:4].isdigit() else 0
    hand=o['hand'] if o else d.get('hand') or base.get(i,{}).get('hand') or ''
    z=o['z'] if o else IOC.get(d['ioc'],d['ioc'])
    add('tennisman',n,max(int(w['s']) if w else 6,o['p'] if o else 0),[a for a in [d['nom']]+(o or {}).get('al',[])+ALT.get(n,[]) if norm(a)!=norm(n)],
        z=z,hand=hand,y=y,w=set(d['w'])|(o['w'] if o else set()),fin=set(d['fin'])|(o['fin'] if o else set()),
        top10=d['rank']<=10 or bool(o and o['top10']),one=d['rank']==1 or bool({key(n),key(d['nom'])}&ones_k) or bool(o and (o['t'] in ones or o['n'] in ones)),
        gold=bool({key(n),key(d['nom'])}&gold_k) or bool(o and o['t'] in gold))
for x in g['D']:
    if x['c']=='tennisman' and id(x) not in used and norm(x['n']) not in seen:
        seen.add(norm(x['n']));keep(x,one=x['t'] in ones or x['n'] in ones,gold=x['t'] in gold)
TN=[x for x in D if x['c']=='tennisman']
print('tennismen',len(TN),'or JO manquants',[a for a in gold_k if not any(x['gold'] and a in {key(y) for y in [x['n']]+x['al']+[x.get('t','')]} for x in TN)])
def t(txt,pred,d,mini=6): cons(txt,'tennisman',pred,d,mini)
for k,txt,d in [('frenchopenresult','Roland-Garros',1),('wimbledonresult','Wimbledon',1),('usopenresult','l’US Open',2),('australianopenresult','l’Open d’Australie',2)]:
    t(f'Un tennisman vainqueur de {txt} en simple',lambda x,k=k:k in x['w'],d)
    if k in('frenchopenresult','wimbledonresult'): t(f'Un tennisman qui a joué au moins une finale en simple à {txt}',lambda x,k=k:k in x['fin'],d)
t('Un tennisman vainqueur d’au moins un tournoi du Grand Chelem en simple',lambda x:bool(x['w']),1)
t('Un tennisman vainqueur d’au moins deux tournois du Grand Chelem différents en simple',lambda x:len(x['w'])>=2,2)
t('Un tennisman qui a été numéro 1 mondial au classement ATP en simple',lambda x:x['one'],1)
t('Un tennisman qui a fait partie des 10 meilleurs mondiaux en simple',lambda x:x['top10'],1)
t('Un tennisman champion olympique en simple',lambda x:x['gold'],3)
t('Un tennisman gaucher',lambda x:x['hand']=='L',1)
t('Un tennisman français gaucher',lambda x:x['hand']=='L' and x['z']=='FR',3)
t('Un tennisman français',lambda x:x['z']=='FR',1)
for z,txt,d in [('US','américain',1),('ES','espagnol',1),('AU','australien',2),('DE','allemand',2),('IT','italien',2),('AR','argentin',2),('SE','suédois',2)]:
    t(f'Un tennisman {txt}',lambda x,z=z:x['z']==z,d)
t('Un tennisman né avant 1960',lambda x:0<x['y']<1960,2)
t('Un tennisman né en 2000 ou après',lambda x:x['y']>=2000,3)
for l in 'RJM': t(f'Un tennisman dont le prénom commence par {l}',lambda x,l=l:norm(x['n'])[:1]==l.lower(),2)
# ================= F1 : tous les pilotes ayant pris un départ
sys.path.append('/tmp/w/src/fus/cache_sp')
from f import P as F1P,flat
starters=[d for d,v in F1P.items() if v['st']>0]
oldF={x['did']:x for x in g['D'] if x['c']=='pilote'}
wf={}
for r in loadr('f1_ids.json'):
    for k in ('fr','en','mul'):
        v=r.get(k)
        if v and (key(v) not in wf or int(r['s'])>int(wf[key(v)]['s'])): wf[key(v)]=r
def yml(d):
    for p in ('/tmp/w/src/f1/raw/drivers/','/tmp/w/src/fus/cache_sp/yml/drivers/',RAW+'f1_'):
        if os.path.exists(p+d+'.yml'): return flat(open(p+d+'.yml').read())
    raise RuntimeError(d)
ALF={'Michael Schumacher':['Schumi'],'Kimi Räikkönen':['Iceman'],'Ayrton Senna':['Magic Senna'],'Juan Manuel Fangio':['El Maestro'],'Sergio Pérez':['Checo'],'Max Verstappen':['Mad Max'],'Alain Prost':['Le Professeur']}
seen=set()
for did in sorted(starters,key=lambda d:-F1P[d]['st']):
    Y=yml(did);o=oldF.get(did);v=F1P[did]
    w=wf.get(key(Y.get('name',''))) or wf.get(key(Y.get('firstName','')+' '+Y.get('lastName','')))
    n=o['n'] if o else ((w.get('fr') or w.get('mul') or w.get('en')) if w else Y['name'])
    n=re.sub(r'\s*\(.*\)$','',n)
    by=int(Y['dateOfBirth'][:4])
    if norm(n) in seen: n=f'{n} ({by})'
    seen.add(norm(n))
    add('pilote',n,o['p'] if o else int(w['s']) if w else 8,[a for a in [Y['name']]+ALF.get(n,[]) if norm(a)!=norm(n)],first=Y.get('firstName',n),z=Y.get('nationalityCountryId'),v=v,y=by)
PI=[x for x in D if x['c']=='pilote']
print('pilotes',len(PI))
def f(t,pred,d,mini=6): cons(t,'pilote',pred,d,mini)
f('Un pilote champion du monde de Formule 1',lambda x:x['v']['titles'],1)
f('Un pilote champion du monde de F1 au moins deux fois',lambda x:x['v']['titles']>=2,2)
f('Un pilote qui a gagné au moins un Grand Prix de Formule 1',lambda x:x['v']['win'],1)
f('Un pilote de F1 qui a gagné au moins 10 Grands Prix',lambda x:x['v']['win']>=10,1)
f('Un pilote de F1 monté sur un podium mais qui n’a jamais gagné de Grand Prix',lambda x:x['v']['pod'] and not x['v']['win'],3)
f('Un pilote de F1 qui n’a jamais fini sur un podium',lambda x:not x['v']['pod'],3)
f('Un pilote qui a signé au moins une pole position en F1',lambda x:x['v']['pole'],2)
for k,txt,d in [('ferrari','Ferrari',1),('mclaren','McLaren',1),('williams','Williams',2),('mercedes','Mercedes',2),('renault','Renault',2),('lotus','Lotus (1958-1994)',3),('red-bull','Red Bull',2),('benetton','Benetton',3),('ligier','Ligier',3),('brabham','Brabham',3),('tyrrell','Tyrrell',3)]:
    f(f'Un pilote qui a couru en F1 pour {txt}',lambda x,k=k:k in x['v']['teams'],d,5 if k=='alpine' else 6)
for z,txt,d in [('france','français',1),('united-kingdom','britannique',1),('italy','italien',2),('germany','allemand',2),('brazil','brésilien',2),('united-states-of-america','américain',2),('finland','finlandais',2),('spain','espagnol',3),('austria','autrichien',3),('australia','australien',3),('belgium','belge',3),('switzerland','suisse',3)]:
    f(f'Un pilote de F1 {txt}',lambda x,z=z:x['z']==z,d)
f('Un pilote français vainqueur d’un Grand Prix de F1',lambda x:x['z']=='france' and x['v']['win'],2)
f('Un pilote au départ d’au moins un Grand Prix de la saison 2026',lambda x:2026 in x['v']['years'],1)
f('Un pilote qui a couru en F1 dans les années 1950',lambda x:any(a<1960 for a in x['v']['years']),3)
f('Un pilote qui a couru en F1 dans les années 1980',lambda x:any(1980<=a<1990 for a in x['v']['years']),2)
f('Un pilote qui a couru en F1 dans les années 1990',lambda x:any(1990<=a<2000 for a in x['v']['years']),2)
f('Un pilote de F1 dont le prénom commence par J',lambda x:norm(x['first']).startswith('j'),2)
