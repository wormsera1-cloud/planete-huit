# suite : pays (liste), sports, villes, écriture
def hosts_table(k):
    return L[k]
# villes hôtes des JO
s=L['List of Olympic Games host cities'];s=s[s.index('sticky-header'):];s=s[:s.index('\n|}')]
HOST=collections.defaultdict(lambda:{'S':[],'W':[],'z':''});HC={'S':collections.defaultdict(list),'W':collections.defaultdict(list)}
year=None
for row in re.split(r'\n\|-',s)[1:]:
    ym=re.search(r'\|\s*(?:rowspan="?\d"?\s*)?(?:style="text-align:center"\s*)?\|\s*(1[89]\d\d|20\d\d)\b',row)
    if ym: year=int(ym[1])
    cm=re.search(r'!\s*scope="?row"?[^|\n]*\|([^\n]*)',row)
    if not cm or not year or year>2026: continue
    sm=re.search(r'\d{4} (Summer|Winter) Olympics\|',row)
    cancel=re.search(r'[Cc]ancel',row)
    if not sm or cancel: continue
    k='S' if sm[1]=='Summer' else 'W'
    cell=cm[1]
    cell=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<ref.*','',cell)
    cell=re.split(r'\{\{(?:efn|refn|sfn)',cell,flags=re.I)[0]
    cities=links(cell)
    zm=re.search(r'\{\{flag(?:country)?\|([^|}]+)(?:\|[^}]*?name=([^|}]+))?',row)
    co=(zm[2] or zm[1]).strip() if zm else ''
    for c in cities: HOST[c][k].append(year);HOST[c]['z']=HOST[c]['z'] or co
HOST['Stockholm']['S']=[1912] # 1956 : seules les épreuves équestres
HOST['London']['S']=[a for a in HOST['London']['S'] if a!=1944];HOST["Cortina d'Ampezzo"]['W']=[1956,2026]
HOST['Berlin']['z']='Germany'
if 'Milan' not in HOST: HOST['Milan']['W']=[2026];HOST['Milan']['z']='Italy'
print('hôtes',{c:(v['S'],v['W'],v['z']) for c,v in HOST.items()})
VFR={'Athens':'Athènes','Paris':'Paris','St. Louis':'Saint-Louis','London':'Londres','Stockholm':'Stockholm','Antwerp':'Anvers','Chamonix':'Chamonix','Amsterdam':'Amsterdam','St. Moritz':'Saint-Moritz','Los Angeles':'Los Angeles','Lake Placid, New York':'Lake Placid','Berlin':'Berlin','Garmisch-Partenkirchen':'Garmisch-Partenkirchen','Oslo':'Oslo','Helsinki':'Helsinki',"Cortina d'Ampezzo":'Cortina d’Ampezzo','Melbourne':'Melbourne','Squaw Valley, California':'Squaw Valley','Palisades Tahoe':'Squaw Valley','Rome':'Rome','Innsbruck':'Innsbruck','Tokyo':'Tokyo','Grenoble':'Grenoble','Mexico City':'Mexico','Sapporo':'Sapporo','Munich':'Munich','Montreal':'Montréal','Moscow':'Moscou','Sarajevo':'Sarajevo','Calgary':'Calgary','Seoul':'Séoul','Albertville':'Albertville','Barcelona':'Barcelone','Lillehammer':'Lillehammer','Atlanta':'Atlanta','Nagano (city)':'Nagano','Nagano':'Nagano','Nagano, Nagano':'Nagano','Olympic Valley, California':'Squaw Valley','Sydney':'Sydney','Salt Lake City':'Salt Lake City','Turin':'Turin','Beijing':'Pékin','Vancouver':'Vancouver','Sochi':'Sotchi','Rio de Janeiro':'Rio de Janeiro','Pyeongchang County':'Pyeongchang','Pyeongchang':'Pyeongchang','Milan':'Milan','Cortina d’Ampezzo':'Cortina d’Ampezzo'}
CITZ={'Athens':'EU','Paris':'EU','Saint-Louis':'US','Londres':'EU','Stockholm':'EU','Anvers':'EU'}
NONHOST='Marseille Lyon Nice Toulouse Bordeaux Lille Nantes Strasbourg Madrid Valence Séville Lisbonne Porto Manchester Liverpool Birmingham Glasgow Dublin Bruxelles Rotterdam Hambourg Francfort Cologne Genève Zurich Lausanne Vienne Prague Budapest Varsovie Copenhague Florence Naples Venise Istanbul Kiev New_York Chicago Boston San_Francisco Washington Miami Dallas Toronto Québec Buenos_Aires Santiago Lima Bogota Sao_Paulo La_Havane Le_Caire Casablanca Alger Tunis Dakar Le_Cap Johannesbourg Nairobi Doha Dubaï Riyad Delhi Bombay Bangkok Singapour Manille Jakarta Hong_Kong Shanghai Osaka Busan Brisbane Auckland Annecy Monaco'.split()
sl=sparql('SELECT ?n ?sl WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?sl }'%' '.join(f'"{c}"@en' for c in HOST),'villes.json')
sl={r['n']:int(r['sl']) for r in sl}
EURO={'Greece','France','United Kingdom','Sweden','Belgium','Netherlands','Switzerland','Germany','West Germany','Nazi Germany','Norway','Finland','Italy','Austria','Soviet Union','Yugoslavia','Spain','Russia'}
ASIA={'Japan','South Korea','China'}
VILLES={}
for c,v in HOST.items():
    n=VFR.get(c)
    if not n: print('ville sans nom',c);n=c
    e=VILLES.setdefault(n,{'S':[],'W':[],'z':v['z'],'sl':0})
    e['S']+=v['S'];e['W']+=v['W'];e['sl']=max(e['sl'],sl.get(c,60))
for n,v in VILLES.items(): add(n,v['sl'],'ville',S=v['S'],W=v['W'],z=v['z'])
EN_={'Lisbonne':'Lisbon','Porto':'Porto','Valence':'Valencia','Séville':'Seville','Francfort':'Frankfurt','Hambourg':'Hamburg','Cologne':'Cologne','Genève':'Geneva','Vienne':'Vienna','Varsovie':'Warsaw','Copenhague':'Copenhagen','Florence':'Florence','Naples':'Naples','Venise':'Venice','Bruxelles':'Brussels','Sao Paulo':'São Paulo','La Havane':'Havana','Le Caire':'Cairo','Alger':'Algiers','Le Cap':'Cape Town','Johannesbourg':'Johannesburg','Riyad':'Riyadh','Dubaï':'Dubai','Bombay':'Mumbai','Manille':'Manila','Bogota':'Bogotá','Québec':'Quebec City','New York':'New York City','Washington':'Washington, D.C.','Santiago':'Santiago','Lyon':'Lyon','Prague':'Prague','Kiev':'Kyiv','Busan':'Busan','Shanghai':'Shanghai','Nantes':'Nantes'}
en=[EN_.get(c.replace('_',' '),c.replace('_',' ')) for c in NONHOST]
qv=sparql('SELECT ?n ?sl WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?sl }'%' '.join(f'"{c}"@en' for c in en),'villes3.json')
pv={r['n']:int(r['sl']) for r in qv};pv={c.replace('_',' '):pv[e] for c,e in zip(NONHOST,en) if e in pv}
for c in NONHOST:
    n=c.replace('_',' ')
    if n in VILLES: continue
    add(n,pv.get(n,100),'ville',S=[],W=[],z='')
def v(txt,pred,d,m='ville'): cons(txt,'ville',pred,d,m,maxf=.65)
v('Une ville qui a accueilli les Jeux olympiques d’été',lambda x:x['S'],1)
v('Une ville qui a accueilli les Jeux olympiques d’hiver',lambda x:x['W'],2)
v('Une ville des États-Unis qui a accueilli des Jeux olympiques',lambda x:(x['S'] or x['W']) and x['z']=='United States',3)
v('Une ville qui a accueilli des Jeux olympiques (été ou hiver) depuis l’an 2000',lambda x:any(a>=2000 for a in x['S']+x['W']),2)
v('Une ville d’Europe qui a accueilli des Jeux olympiques',lambda x:(x['S'] or x['W']) and x['z'] in EURO,1)
v('Une ville hors d’Europe qui a accueilli des Jeux olympiques',lambda x:(x['S'] or x['W']) and x['z'] not in EURO,2)
v('Une ville d’Asie qui a accueilli des Jeux olympiques',lambda x:x['z'] in ASIA,3)

# ---------- pays
codes={c['translations']['fra']['common']:c for c in CJ}
EXTRA=['Angleterre','Écosse','Pays de Galles','Irlande du Nord','URSS','Yougoslavie','Tchécoslovaquie']
names=[c['translations']['fra']['common'] for c in CJ if c.get('independent')]+EXTRA
for n in {k for d in P_.values() for k,v_ in d.items()}:
    if n not in names and n in codes: names.append(n)
P_['wc']['Hongrie']=0
iso={c['translations']['fra']['common']:c['cca2'] for c in CJ}
psl=sparql('SELECT ?n (MAX(?s) AS ?sl) WHERE { VALUES ?n {%s} ?x wdt:P297 ?n; wikibase:sitelinks ?s } GROUP BY ?n'%' '.join(f'"{iso[n]}"' for n in names if n in iso),'pays_iso.json')
psl={r['n']:int(r['sl']) for r in psl};psl={n:psl[i] for n,i in iso.items() if i in psl}
psl.update({'Angleterre':300,'Écosse':270,'Pays de Galles':260,'Irlande du Nord':220,'URSS':280,'Yougoslavie':200,'Tchécoslovaquie':190}) # ordre de grandeur
def hosts(cities_k):
    return {NM.get(x,x) for x in cities_k}
jo={'S':{NM.get(v_['z'],v_['z']) for v_ in HOST.values() if v_['S']},'W':{NM.get(v_['z'],v_['z']) for v_ in HOST.values() if v_['W']}}
for k in jo:
    fix={'Kingdom of Greece':'Grèce','Nazi Germany':'Allemagne','Grande-Bretagne':'Royaume-Uni'}
    jo[k]={fix.get(a,a) for a in jo[k]}
jo['S'].discard('');print('pays JO',jo)
# pays hôtes de la Coupe du monde (liste des finales)
s=L['List of FIFA World Cup finals'];s=s[s.index('List of final matches'):];s=s[:s.index('\n|}')]
host=set()
for y,hn in re.findall(r'\[\[(\d{4}) FIFA World Cup final[^\]]*\|',s) and []: pass
HOSTWC='1930:Uruguay|1934:Italy|1938:France|1950:Brazil|1954:Switzerland|1958:Sweden|1962:Chile|1966:England|1970:Mexico|1974:West Germany|1978:Argentina|1982:Spain|1986:Mexico|1990:Italy|1994:United States|1998:France|2002:South Korea,Japan|2006:Germany|2010:South Africa|2014:Brazil|2018:Russia|2022:Qatar|2026:United States,Canada,Mexico'
h=L['FIFA World Cup hosts']
for part in HOSTWC.split('|'):
    y,cs=part.split(':')
    for c in cs.split(','):
        assert re.search(y,h) and c.split()[-1] in h
        host.add(NM.get(c,c))
def sq(k): return P_[k]
wins=lambda d:{a for a,n in d.items() if n}
fin=lambda d:set(d)
PS={n:n for n in dict.fromkeys(names)}
for k_,d_ in list(P_.items())+[('hôtes',{a:1 for a in host}),('jo',{a:1 for a in jo['S']|jo['W']})]:
    abs_=[a for a,v_ in d_.items() if a not in PS and (v_ or k_ in ('wc','euro'))]
    assert not abs_,(k_,abs_)
for n in PS:
    c=codes.get(n)
    add(n,psl.get(n,100),'pays',cont=(c or {}).get('region') or ('Europe' if n in EXTRA else ''))
def p(txt,pred,d,m,mini=6):
    cons(txt,'pays',lambda x:pred(x['n']),d,m,mini)
p('Un pays qui a gagné la Coupe du monde de football',lambda n:n in wins(P_['wc']),1,'pays-foot')
p('Un pays qui a joué une finale de Coupe du monde de football',lambda n:n in fin(P_['wc']),2,'pays-foot')
p('Un pays qui a gagné l’Euro de football',lambda n:n in wins(P_['euro']),1,'pays-foot')
p('Un pays qui a joué une finale de l’Euro',lambda n:n in fin(P_['euro']),2,'pays-foot')
p('Un pays qui a gagné la Copa América',lambda n:n in wins(P_['copa']),2,'pays-foot')
p('Un pays qui a gagné la Coupe d’Afrique des nations',lambda n:n in wins(P_['can']),2,'pays-foot')
p('Un pays qui a organisé la Coupe du monde de football (jusqu’en 2026)',lambda n:n in host,1,'pays-hote')
p('Un pays qui a accueilli les Jeux olympiques d’été',lambda n:n in jo['S'],1,'pays-hote')
p('Un pays qui a accueilli les Jeux olympiques d’hiver',lambda n:n in jo['W'],2,'pays-hote')
p('Un pays qui a gagné la Coupe Davis (tennis)',lambda n:n in wins(P_['davis']),2,'pays-autre')
p('Un pays champion du monde de handball masculin',lambda n:n in wins(P_['hand']),3,'pays-autre')
p('Un pays champion du monde de basket masculin',lambda n:n in wins(P_['bask']),3,'pays-autre')

# ---------- sports (saison : listes Wikipédia ; traits évidents annotés à la main)
# nom;page en.wikipedia;traits : b=ballon ou balle, r=raquette, c=combat, g=glace ou neige, e=sur ou dans l'eau, q=équipe
SP='''Athlétisme;Athletics (sport);|Natation;Swimming (sport);e|Football;Association football;bq|Basket-ball;Basketball;bq|Handball;Handball;bq|Volley-ball;Volleyball;bq|Rugby à sept;Rugby sevens;bq|Hockey sur gazon;Field hockey;bq|Water-polo;Water polo;bqe|Tennis;Tennis;br|Tennis de table;Table tennis;br|Badminton;Badminton;r|Golf;Golf;b|Judo;Judo;c|Taekwondo;Taekwondo;c|Boxe;Boxing;c|Escrime;Fencing;c|Lutte;Wrestling;c|Gymnastique artistique;Artistic gymnastics;|Gymnastique rythmique;Rhythmic gymnastics;|Trampoline;Trampolining;|Haltérophilie;Olympic weightlifting;|Aviron;Rowing (sport);e|Canoë-kayak;Canoeing;e|Voile;Sailing (sport);e|Surf;Surfing;e|Plongeon;Diving (sport);e|Natation artistique;Artistic swimming;e|Cyclisme sur route;Road bicycle racing;|Cyclisme sur piste;Track cycling;|VTT;Mountain biking;|BMX;BMX;|Équitation;Equestrianism;|Tir à l’arc;Archery;|Tir sportif;Shooting sports;|Triathlon;Triathlon;|Pentathlon moderne;Modern pentathlon;|Escalade;Sport climbing;|Skateboard;Skateboarding;|Breaking;Breakdancing;|Ski alpin;Alpine skiing;g|Ski de fond;Cross-country skiing (sport);g|Saut à ski;Ski jumping;g|Biathlon;Biathlon;g|Combiné nordique;Nordic combined;g|Ski acrobatique;Freestyle skiing;g|Snowboard;Snowboarding;g|Patinage artistique;Figure skating;g|Patinage de vitesse;Speed skating;g|Short-track;Short-track speed skating;g|Hockey sur glace;Ice hockey;gq|Curling;Curling;gq|Bobsleigh;Bobsleigh;g|Luge;Luge;g|Skeleton;Skeleton (sport);g|Ski-alpinisme;Ski mountaineering;g|Karaté;Karate;c|Squash;Squash (sport);br|Cricket;Cricket;bq|Baseball;Baseball;bq|Softball;Softball;bq|Crosse;Lacrosse;bq|Flag football;Flag football;bq|Rugby à XV;Rugby union;bq|Pétanque;Pétanque;b|Bowling;Ten-pin bowling;b|Billard;Cue sports;b|Fléchettes;Darts;|Échecs;Chess;|Polo;Polo;bq|Netball;Netball;bq|Futsal;Futsal;bq|Padel;Padel;br|Racquetball;Racquetball;br|Kitesurf;Kiteboarding;e|Kickboxing;Kickboxing;c|Sumo;Sumo;c|Parachutisme;Parachuting;|Formule 1;Formula One;|MotoGP;Grand Prix motorcycle racing;|Rallye;Rallying;'''
SP=[a.split(';') for a in SP.split('|')]
RS=resolve([a[1] for a in SP])
q=sparql('SELECT ?n ?sl WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?sl }'%' '.join(f'"{RS[a[1]]}"@en' for a in SP),'sports2.json')
q={r['n']:int(r['sl']) for r in q};q={a[1]:q[RS[a[1]]] for a in SP if RS[a[1]] in q}
# programmes officiels : JO d'été de Paris 2024 et JO d'hiver de Milan-Cortina 2026
E24=set('Athlétisme Natation Football Basket-ball Handball Volley-ball Rugby_à_sept Hockey_sur_gazon Water-polo Tennis Tennis_de_table Badminton Golf Judo Taekwondo Boxe Escrime Lutte Gymnastique_artistique Gymnastique_rythmique Trampoline Haltérophilie Aviron Canoë-kayak Voile Surf Plongeon Natation_artistique Cyclisme_sur_route Cyclisme_sur_piste VTT BMX Équitation Tir_à_l’arc Tir_sportif Triathlon Pentathlon_moderne Escalade Skateboard Breaking'.replace('_','§').split());E24={a.replace('§',' ') for a in E24}
W26=set('Ski alpin|Ski de fond|Saut à ski|Biathlon|Combiné nordique|Ski acrobatique|Snowboard|Patinage artistique|Patinage de vitesse|Short-track|Hockey sur glace|Curling|Bobsleigh|Luge|Skeleton|Ski-alpinisme'.split('|'))
ALS={'Basket-ball':['Basket'],'Volley-ball':['Volley'],'Handball':['Hand'],'Football':['Foot'],'Tennis de table':['Ping-pong'],'Cyclisme sur route':['Cyclisme'],'Gymnastique artistique':['Gymnastique','Gym'],'Short-track':['Patinage de vitesse sur piste courte'],'Formule 1':['F1']}
for n,pg,tr in SP: add(n,q.get(pg,60),'sport',ALS.get(n,[]),tr=tr,e=n in E24,w=n in W26)
def sp(txt,pred,d,m='sport'): cons(txt,'sport',pred,d,m,maxf=.65)
sp('Un sport au programme des Jeux olympiques d’hiver 2026',lambda x:x['w'],1)
sp('Un sport au programme des Jeux olympiques de Paris 2024',lambda x:x['e'],1)
sp('Un sport collectif qui se joue avec un ballon ou une balle',lambda x:'b' in x['tr'] and 'q' in x['tr'],1)
sp('Un sport qui se joue avec une raquette',lambda x:'r' in x['tr'],2)
sp('Un sport de combat',lambda x:'c' in x['tr'],1)
sp('Un sport qui se pratique dans l’eau ou sur l’eau',lambda x:'e' in x['tr'],2)

# ---------- contrôle et écriture
# retire les champs de travail
import random
names_=collections.Counter((x['c'],norm(x['n'])) for x in D)
print('doublons',[k for k,v_ in names_.items() if v_>1])
assert all(0<=i<len(D) and D[i]['c']==q_['c'] for q_ in Q for i in q_['a'])
assert len({q_['t'] for q_ in Q})==len(Q)
models=collections.Counter(q_['m'] for q_ in Q)
print('dictionnaire',len(D),collections.Counter(x['c'] for x in D))
print('consignes',len(Q),collections.Counter(q_['c'] for q_ in Q),collections.Counter(q_['d'] for q_ in Q),models.most_common(5))
assert max(models.values())<=.15*len(Q)
os.makedirs('/tmp/w/src/fus',exist_ok=True)
json.dump({'dict':[{k:x[k] for k in ('n','p','al','c') if k in x} for x in D],'q':[{k:q_[k] for k in ('t','c','d','a')} for q_ in Q]},open('/tmp/w/src/fus/sp.json','w'),ensure_ascii=False,separators=(',',':'))
with open(C+'relecture.txt','w') as f_:
    for q_ in Q: f_.write(f"{q_['t']} ({len(q_['a'])}) : {', '.join(D[i]['n'] for i in q_['a'])}\n")
