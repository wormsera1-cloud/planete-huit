import urllib.request,urllib.error,os,time,concurrent.futures as cf
B='https://raw.githubusercontent.com/f1db/f1db/main/src/data/'
R='/tmp/w/src/f1/raw/'
def get(p):
    f=R+p
    if os.path.exists(f): return open(f).read()
    if os.path.exists(f+'.404'): return None
    for i in range(5):
        try:
            d=urllib.request.urlopen(urllib.request.Request(B+p,headers={'User-Agent':'planete-huit-build/1.0'}),timeout=40).read().decode()
            break
        except urllib.error.HTTPError as e:
            if e.code==404:
                os.makedirs(os.path.dirname(f),exist_ok=True);open(f+'.404','w').close();return None
            time.sleep(5*(i+1))
        except Exception: time.sleep(5*(i+1))
    else: raise RuntimeError(p)
    os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w').write(d);return d
GP='great-britain monaco indianapolis switzerland belgium france italy germany spain netherlands argentina portugal morocco pescara united-states south-africa mexico austria canada brazil sweden japan united-states-west san-marino europe detroit dallas australia hungary pacific luxembourg malaysia bahrain china turkey europe singapore abu-dhabi korea india russia azerbaijan styria 70th-anniversary tuscany eifel emilia-romagna sakhir qatar saudi-arabia miami las-vegas caesars-palace mexico-city sao-paulo barcelona-catalunya madrid'.split()
GP=list(dict.fromkeys(GP))
def season(y):
    races=[];used=[]
    ex=cf.ThreadPoolExecutor(12)
    for r in range(1,30):
        fs=list(ex.map(lambda g:(g,get(f'seasons/{y}/races/{r:02d}-{g}/race.yml')),[g for g in GP if g not in used]))
        hit=[g for g,d in fs if d]
        if not hit: break
        used.append(hit[0]);races.append(f'seasons/{y}/races/{r:02d}-{hit[0]}/')
    return races
def download():

    with cf.ThreadPoolExecutor(3) as e: S=dict(zip(range(1950,2027),e.map(season,range(1950,2027))))
    print({y:len(v) for y,v in S.items()},sum(map(len,S.values())))
    open(R+'races.txt','w').write('\n'.join(x for v in S.values() for x in v))
    files=[x+n for v in S.values() for x in v for n in ('race-results.yml','qualifying-results.yml','fastest-laps.yml','sprint-race-results.yml')]+[f'seasons/{y}/driver-standings.yml' for y in S]
    with cf.ThreadPoolExecutor(16) as e: list(e.map(get,files))
    print('done')
    return S

import html.parser,re,sys,json,glob,collections,datetime,urllib.parse,unicodedata
D='/tmp/w/src/f1/'
def yml(t):
    """mini lecteur des listes plates f1db"""
    out=[];cur=None
    for l in t.split('\n'):
        m=re.match(r'^(- |  )([A-Za-z0-9]+):\s*(.*)$',l)
        if not m: continue
        if m[1]=='- ': cur={};out.append(cur)
        if cur is not None: cur[m[2]]=m[3].strip('"')
    return out
def flat(t): return {m[1]:m[2].strip('"') for m in re.finditer(r'^([A-Za-z0-9]+):[ \t]*(.*)$',t or '',re.M)}
def sparql(sp,f):
    if not os.path.exists(f):
        r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':sp,'format':'json'}).encode(),headers={'User-Agent':'planete-huit-build/1.0'}),timeout=120).read()
        open(f,'wb').write(r);time.sleep(1)
    return json.load(open(f))['results']['bindings']
def norm(s): return ' '.join(sorted(re.sub(r'[^a-z ]',' ',unicodedata.normalize('NFD',s.lower().replace('ø','o')).encode('ascii','ignore').decode()).split()))

S=download()
races=open(R+'races.txt').read().split()
P=collections.defaultdict(lambda:dict(gp=0,vic=0,pod=0,pole=0,polegrid=0,mt=0,pts=0.0,ab=0,tours=0,seasons=set(),teams=set(),seq=0,cur=0,dates=[],titres=0))
last=None
for p in races:
    y=int(p.split('/')[1]); date=flat(get(p+'race.yml'))['date']
    res=yml(get(p+'race-results.yml') or '')
    if not res: print('sans résultats',p); continue
    last=date
    starters={}
    for r in res:
        d=r['driverId'];pos=r['position']
        P[d]['pts']+=float(r.get('points') or 0)
        if pos in('DNS','DNQ','DNPQ','DNP','EX'): continue
        starters.setdefault(d,[]).append(r)
    q=yml(get(p+'qualifying-results.yml') or '')
    for r in q:
        if r['position']=='1': P[r['driverId']]['pole']+=1
    for d in {r['driverId'] for r in res if r.get('gridPosition')=='1'}: P[d]['polegrid']+=1
    for r in yml(get(p+'fastest-laps.yml') or ''):
        if r['position']=='1': P[r['driverId']]['mt']+=1
    for r in yml(get(p+'sprint-race-results.yml') or ''): P[r['driverId']]['pts']+=float(r.get('points') or 0)
    for d,rs in starters.items():
        x=P[d];x['gp']+=1;x['seasons'].add(y);x['dates'].append(date)
        nums=[int(r['position']) for r in rs if r['position'].isdigit()]
        best=min(nums) if nums else 99
        x['vic']+=best==1;x['pod']+=best<=3
        x['cur']=x['cur']+1 if best==1 else 0;x['seq']=max(x['seq'],x['cur'])
        x['ab']+=all(r['position']=='DNF' for r in rs)
        x['tours']+=sum(int(r['laps'] or 0) for r in rs)
        x['teams']|={r['constructorId'] for r in rs}
for y in S:
    t=yml(get(f'seasons/{y}/driver-standings.yml') or '')
    if t: P[t[0]['driverId']]['titres']+=1
print('dernière course',last)
grid26={d for p in races if '/2026/' in p for r in yml(get(p+'race-results.yml') or '') if r['position'] not in('DNS','DNQ') for d in [r['driverId']]}
champions={d for d,x in P.items() if x['titres']}
extra="""pierre-gasly esteban-ocon isack-hadjar romain-grosjean jean-eric-vergne charles-pic jules-bianchi franck-montagny olivier-panis jean-alesi rene-arnoux didier-pironi patrick-depailler jacques-laffite patrick-tambay francois-cevert jean-pierre-beltoise jean-pierre-jabouille jean-pierre-jarier maurice-trintignant jean-behra francois-hesnault erik-comas eric-bernard paul-belmondo yannick-dalmas philippe-alliot philippe-streiff sebastien-bourdais
gilles-villeneuve ronnie-peterson stirling-moss david-coulthard rubens-barrichello felipe-massa mark-webber juan-pablo-montoya ralf-schumacher mick-schumacher jacky-ickx carlos-reutemann gerhard-berger riccardo-patrese michele-alboreto heinz-harald-frentzen giancarlo-fisichella eddie-irvine jarno-trulli robert-kubica daniel-ricciardo pastor-maldonado vitaly-petrov kamui-kobayashi takuma-sato zsolt-baumgartner narain-karthikeyan nick-heidfeld martin-brundle johnny-herbert derek-warwick elio-de-angelis stefan-bellof wolfgang-von-trips peter-collins tony-brooks dan-gurney bruce-mclaren lella-lombardi alex-zanardi kevin-magnussen nikita-mazepin nyck-de-vries logan-sargeant daniil-kvyat heikki-kovalainen timo-glock adrian-sutil thierry-boutsen aguri-suzuki ukyo-katayama andrea-de-cesaris clay-regazzoni jose-froilan-gonzalez""".split()
manq=[d for d in extra if d not in P or not P[d]['gp']]
print('extra inconnus',manq)
score=lambda d:P[d]['vic']*20+P[d]['pod']*5+P[d]['pts']*.05+P[d]['gp']*.5+P[d]['pole']*3
sel=list(dict.fromkeys([d for d in grid26]+sorted(champions)+[d for d in extra if d not in manq]))
for d in sorted((d for d in P if P[d]['gp']),key=score,reverse=True):
    if len(sel)>=140: break
    if d not in sel: sel.append(d)

W=sparql('SELECT ?x ?en ?fr ?dob ?s WHERE { ?x wdt:P106 wd:Q10841764; wikibase:sitelinks ?s; wdt:P569 ?dob. ?x rdfs:label ?en FILTER(lang(?en) IN ("en","mul")) OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} }',D+'wd.json')
bydob=collections.defaultdict(list)
for b in W: bydob[b['dob']['value'][:10]].append(b)
noms=' '.join(json.dumps(flat(get(f'drivers/{d}.yml'))['name'],ensure_ascii=False)+'@en '+json.dumps(flat(get(f'drivers/{d}.yml'))['name'],ensure_ascii=False)+'@mul' for d in sel)
W+=sparql('SELECT DISTINCT ?x ?en ?fr ?dob ?s WHERE { VALUES ?n {'+noms+'} ?x rdfs:label|skos:altLabel ?n; wdt:P31 wd:Q5; wikibase:sitelinks ?s; wdt:P569 ?dob. ?x rdfs:label ?en FILTER(lang(?en) IN ("en","mul")) OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} }',D+'wd2.json')
bydob=collections.defaultdict(list)
for b in W: bydob[b['dob']['value'][:10]].append(b)
W2=sparql('SELECT ?x ?en ?fr ?dob ?s WHERE { VALUES ?t {"Philippe Alliot"@en "Stefan Bellof"@en} ?a schema:about ?x; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?t. ?x wikibase:sitelinks ?s. BIND(?t AS ?en) OPTIONAL{?x wdt:P569 ?dob} OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} }',D+'wd3.json')
items=[];fails=[]
for d in sel:
    m=flat(get(f'drivers/{d}.yml'));x=P[d];dob=m['dateOfBirth']
    c=bydob.get(dob,[])
    toks=set(norm(m['name']).split())|set(norm(m['fullName']).split())
    c=sorted([b for b in c if set(norm(b['en']['value']).split())&toks],key=lambda b:-int(b['s']['value']))
    if not c:  # date divergente : même nom
        c=sorted([b for b in W if norm(b['en']['value'])==norm(m['name']) and b['dob']['value'][:4]==dob[:4]],key=lambda b:-int(b['s']['value']))
    if not c: c=[b for b in W2 if norm(b['en']['value'])==norm(m['name'])]
    if not c: fails.append(d);continue
    b=c[0]
    iso=flat(get(f"countries/{m['nationalityCountryId']}.yml"))
    age=lambda a:int((datetime.date.fromisoformat(a)-datetime.date.fromisoformat(dob)).days/365.2425*10)/10
    a,z=min(x['dates']),max(x['dates']);act=int(d in grid26)
    items.append(dict(id=d,q=b['x']['value'].split('/')[-1],nom=b.get('fr',b['en'])['value'],z=iso['alpha2Code'],an=int(dob[:4]),actif=act,k=0,
        info=f"{iso.get('demonym') or iso['name']}, {a[:4]}-{'auj.' if act else z[:4]}",s=int(b['s']['value']),x=x,
        v=dict(gp=x['gp'],victoires=x['vic'],poles=x['polegrid'],podiums=x['pod'],meilleurs=x['mt'],titres=x['titres'],points=int(x['pts']) if x['pts']==int(x['pts']) else round(x['pts'],2),
          pctvic=round(100*x['vic']/x['gp'],1),pctpod=round(100*x['pod']/x['gp'],1),saisons=len(x['seasons']),abandons=x['ab'],
          debut=age(a),dernier=age(z),ecuries=len(x['teams']),serie=x['seq'],tours=x['tours'],naissance=int(dob[:4]),celebrite=int(b['s']['value']))))
print('sans Wikidata',fails)

# --- recoupement Wikipédia (liste des pilotes) ; pole positions officielles
def wp(page,f):
    if not os.path.exists(f):
        u='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='parse',page=page,prop='wikitext',format='json',formatversion=2,redirects=1))
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'planete-huit-build/1.0'}),timeout=60).read();open(f,'wb').write(r);time.sleep(4)
    return json.load(open(f))['parse']['wikitext']
class Tab(html.parser.HTMLParser):
    def __init__(s): super().__init__();s.rows=[];s.c=None;s.skip=0
    def handle_starttag(s,t,a):
        if t=='tr': s.rows.append([])
        elif t in('td','th') and s.rows: s.c=''
        elif t in('sup','style'): s.skip+=1
    def handle_endtag(s,t):
        if t in('td','th') and s.c is not None: s.rows[-1].append(s.c.strip());s.c=None
        elif t in('sup','style'): s.skip-=1
    def handle_data(s,d):
        if s.c is not None and not s.skip: s.c+=d
def wphtml(page,f):
    if not os.path.exists(f):
        u='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='parse',page=page,prop='text',format='json',formatversion=2,redirects=1))
        for i in range(12):
            try: r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'planete-huit-build/1.0'}),timeout=90).read();break
            except urllib.error.HTTPError as e:
                if e.code!=429 or i==11: raise
                time.sleep(int(e.headers.get('Retry-After') or 0) or min(30*(i+1),120))
        open(f,'wb').write(r);time.sleep(4)
    return json.load(open(f))['parse']['text']
h=Tab();h.feed(wphtml('List of Formula One drivers',D+'wp_drivers_html.json'))
T={}
for r in h.rows:
    if len(r)>=11 and re.search(r'\d',r[4]):
        num=lambda c:float(re.findall(r'[\d.]+',c.replace(',',''))[0]) if re.match(r'\s*\d',c) else None
        T[norm(re.sub(r'[~^*†‡#]','',r[0]))]=dict(zip('titres entries gp poles victoires podiums meilleurs points'.split(),map(num,r[3:11])))
ecarts=[];nonvu=[]
for it in items:
    n=norm(it['id'].replace('-',' '));w=T.get(n)
    if not w:
        c=[k for k in T if set(k.split())<=set(n.split()) or set(n.split())<=set(k.split())]
        w=T[c[0]] if len(c)==1 else None
    if not w: nonvu.append(it['id']);continue
    for k in ('gp','poles','victoires','podiums','meilleurs','points'):
        if w[k] is not None and abs(w[k]-it['v'][k])>0.01: ecarts.append((it['id'],k,it['v'][k],w[k]))
    for k in ('gp','poles','victoires','podiums','meilleurs'):   # chiffres officiels
        if w[k] is not None: it['v'][k]=int(w[k])
    for k,n in (('pctvic','victoires'),('pctpod','podiums')): it['v'][k]=round(100*it['v'][n]/it['v']['gp'],1)
print('recoupement Wikipédia: non trouvés',nonvu,'\nécarts',len(ecarts),ecarts)

# ---------- catégories et écriture ----------
for n,it in enumerate(sorted(items,key=lambda i:-(i['s']+(20 if i['z']=='FR' else 0)))): it['k']=int(n<55)
items=[i for i in items if i['id']!='ryo-hirakawa']
for it in items:
    if it['id']=='alex-zanardi': it['nom']='Alex Zanardi'
for it in items: it['v']['jeune']=it['v']['naissance']
FR={'United Kingdom':'Britannique'}
NAT=dict(GB='Britannique',FR='Français',IT='Italien',DE='Allemand',BR='Brésilien',US='Américain',AT='Autrichien',FI='Finlandais',AU='Australien',ES='Espagnol',NL='Néerlandais',BE='Belge',CH='Suisse',AR='Argentin',CA='Canadien',NZ='Néo-Zélandais',SE='Suédois',ZA='Sud-Africain',MX='Mexicain',JP='Japonais',CO='Colombien',PL='Polonais',RU='Russe',DK='Danois',MC='Monégasque',TH='Thaïlandais',CN='Chinois',VE='Vénézuélien',IN='Indien',HU='Hongrois')
for it in items:
    deb,finp=it['info'].rsplit(', ',1)[1].split('-')
    it['info']=f"{NAT.get(it['z'],deb and it['z'])}, {deb}-{finp.replace('auj.','aujourd’hui')}"
U='https://github.com/f1db/f1db';Y='décembre 2026'
C=[]
def c(id,e,n,t,g,u,x,asc=0,f='',z=0,s='F1DB et Wikipédia',src=U,note=''):
    C.append(dict(id=id,e=e,n=n,t=t,g=g,u=u,x=x,s=s,y=Y,src=src,asc=asc,f=f,z=z,note=note))
c('gp','🏁','Grands Prix disputés','Départs en course','Carrière','courses','Nombre de Grands Prix dont le pilote a pris le départ. Les non-qualifications et les courses sprint ne comptent pas.',f='duree')
c('victoires','🏆','Victoires','Grands Prix gagnés','Palmarès','victoires','Nombre de Grands Prix remportés, depuis 1950. Les courses sprint ne comptent pas.',f='victoires',z=1)
c('poles','⏱️','Pole positions','Meilleure place au départ','Palmarès','poles','Nombre de fois où le pilote a signé la pole, c’est-à-dire la première place des qualifications officielles.',f='poles',z=1,s='Wikipédia',src='https://en.wikipedia.org/wiki/List_of_Formula_One_drivers')
c('podiums','🥉','Podiums','Top 3 à l’arrivée','Palmarès','podiums','Nombre de Grands Prix terminés à la 1re, 2e ou 3e place.',f='podiums',z=1)
c('meilleurs','⚡','Meilleurs tours','Le tour le plus rapide','Performance','tours','Nombre de Grands Prix où le pilote a réussi le tour le plus rapide en course.',f='meilleurs',z=1)
c('titres','👑','Titres mondiaux','Champion du monde','Palmarès','titres','Nombre de championnats du monde des pilotes remportés.',f='titres',z=1)
c('points','🔢','Points marqués','Total en carrière','Carrière','points','Points additionnés en course et en sprint. Les barèmes ont beaucoup changé : les pilotes récents sont avantagés.',f='points')
c('pctvic','📈','Taux de victoires','Victoires par départ','Performance','%','Part des Grands Prix disputés qui ont été gagnés.',f='victoires',z=1)
c('pctpod','📊','Taux de podiums','Podiums par départ','Performance','%','Part des Grands Prix disputés terminés dans les trois premiers.',f='podiums',z=1)
c('saisons','📅','Saisons disputées','Années avec un départ','Carrière','saisons','Nombre d’années où le pilote a pris au moins un départ en Grand Prix.',f='duree')
c('abandons','💨','Abandons','Courses non terminées','Carrière','abandons','Nombre de départs sans rallier l’arrivée (panne, accident…). Les disqualifications ne comptent pas.',f='abandons')
c('debut','🐣','Débuts les plus jeunes','Âge au premier départ','Profil','ans','Âge lors du tout premier Grand Prix. Le plus jeune est premier.',asc=1,f='debut')
c('dernier','🧓','Course la plus tardive','Âge au dernier départ','Profil','ans','Âge lors du dernier Grand Prix disputé (pour les pilotes en activité, leur course la plus récente).',f='dernier')
c('ecuries','🔧','Écuries différentes','Équipes en course','Carrière','écuries','Nombre d’écuries différentes pour lesquelles le pilote a pris un départ. Un changement de nom compte comme une nouvelle écurie.',f='ecuries')
c('serie','🔥','Victoires d’affilée','Meilleure série','Performance','victoires','Plus grand nombre de Grands Prix gagnés de suite, parmi ceux que le pilote a disputés.',f='serie',z=1)
c('tours','🔄','Tours parcourus','En course','Carrière','tours','Total des tours bouclés en Grand Prix pendant toute la carrière.',f='duree')
c('naissance','🎩','Les plus anciens','Né le plus tôt','Profil','','Année de naissance : le plus ancien est premier.',asc=1,f='age')
c('jeune','🍼','Les plus jeunes','Né le plus tard','Profil','','Année de naissance : le plus jeune est premier.',f='age')
c('celebrite','🌟','Célébrité','Pages Wikipédia dans le monde','Profil','langues','Nombre de langues dans lesquelles le pilote a une page Wikipédia.',f='celebrite',s='Wikidata',src='https://www.wikidata.org')
PRE=[('f11','Classique','🎯','gp victoires poles titres debut ecuries naissance celebrite'),
     ('f12','Palmarès','🏆','victoires podiums titres serie points pctvic meilleurs celebrite'),
     ('f13','Endurance','🔄','gp tours saisons abandons dernier ecuries points jeune'),
     ('f14','Vitesse pure','⚡','poles meilleurs pctvic pctpod debut serie tours jeune')]
for it in items: del it['id'],it['s'],it['x']
for cat in C:
    l=sorted([(i['v'][cat['id']],i['nom']) for i in items if cat['id'] in i['v']],reverse=not cat['asc'])
    tete=[n for v,n in l if v==l[0][0]]
    cat['x']+=f" Numéro 1 ici : {tete[0]}." if len(tete)==1 else f" En tête : {', '.join(tete[:3])}{'…' if len(tete)>3 else ''} (ex æquo)."
    print(cat['id'],len(l),'| top',l[:7],'| fin',l[-3:])
assert len({i['q'] for i in items})==len(items)
json.dump(dict(items=items,cats=C,pre=[dict(id=a,n=b,e=e,k=k) for a,b,e,k in PRE]),open(D+'deck.json','w'),ensure_ascii=False,separators=(',',':'))
print('items',len(items),'connus',sum(i['k'] for i in items),'actifs',sum(i['actif'] for i in items),sorted({i['z'] for i in items}))
