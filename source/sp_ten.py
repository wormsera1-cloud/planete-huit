import csv,json,collections,re,os,time,datetime,urllib.request,urllib.parse,urllib.error,unicodedata,sys
D='/tmp/w/src/ten/';R=D+'raw/'
UA={'User-Agent':'planete-huit-build/1.0'}
def dl(url,f,data=None,pause=0):
    if not os.path.exists(f):
        for i in range(12):
            try: r=urllib.request.urlopen(urllib.request.Request(url,data=data,headers=UA),timeout=120).read();break
            except urllib.error.HTTPError as e:
                if e.code!=429 or i==11: raise
                time.sleep(int(e.headers.get('Retry-After') or 0) or min(30*(i+1),120))
        open(f,'wb').write(r);time.sleep(pause)
    return f
os.makedirs(R,exist_ok=True)
TML='https://raw.githubusercontent.com/Tennismylife/TML-Database/master/'
EQUIPE=re.compile(r'United Cup|ATP Cup|Nations Cup|World Team|Next ?Gen|Laver',re.I)
P=collections.defaultdict(lambda:collections.Counter())
info={};slam=collections.defaultdict(set);first={};years=collections.defaultdict(set)
fin=''
for y in range(1968,2027):
    for r in csv.DictReader(open(dl(TML+f'{y}.csv',R+f'{y}.csv'),encoding='utf-8')):
        lv=r['tourney_level'];rd=r['round'];date=r['tourney_date'];fin=max(fin,date)
        if rd.startswith('Q') and rd!='QF': continue
        w,l=r['winner_id'],r['loser_id']
        for side,i in(('winner',w),('loser',l)):
            info[i]=dict(nom=r[side+'_name'],ioc=r[side+'_ioc'],hand=r[side+'_hand'],ht=r[side+'_ht'] or info.get(i,{}).get('ht',''))
            years[i].add(y)
            if lv=='G': slam[i].add(r['tourney_id'])
            rk=r[side+'_rank']
            if rk.isdigit() and int(rk)>0: P[i]['rank']=min(P[i]['rank'] or 9999,int(rk))
        if 'W/O' in r['score'].upper().replace('WALKOVER','W/O') : played=False
        else: played=True
        s=r['surface']
        if played:
            P[w]['w']+=1;P[l]['l']+=1
            if lv=='G' and 'Roland' in r['tourney_name']: P[w]['rg']+=1
            if r['loser_rank'].isdigit() and 0<int(r['loser_rank'])<=10: P[w]['top10']+=1
            for pre,i in(('w_',w),('l_',l)):
                if (r[pre+'ace'] or '')!='' and (r[pre+'svpt'] or '') not in('','0'): P[i]['aces']+=int(float(r[pre+'ace']));P[i]['nace']+=1
        if rd=='F' and lv!='D' and not EQUIPE.search(r['tourney_name']):
            P[w]['finales']+=1;P[l]['finales']+=1;P[w]['titres']+=1
            P[w][{'Clay':'terre','Grass':'gazon','Hard':'dur'}.get(s,'autre')]+=1
            if lv=='G': P[w]['gc']+=1
            if lv=='M': P[w]['m1000']+=1
            first[w]=min(first.get(w,'9'),date)
print('TML jusqu’au',fin)

base={r['id']:r for r in csv.DictReader(open(dl(TML+'ATP_Database.csv',R+'ATP_Database.csv'),encoding='latin-1'))}
def norm(s): return ' '.join(re.sub(r'[^a-z ]',' ',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).split())
def bd(i):
    b=(base.get(i,{}).get('birthdate') or '')
    return b if len(b)==8 and b.isdigit() else ''
cand=[i for i in info if (P[i]['titres']>=3 or 0<P[i]['rank']<=8 or (info[i]['ioc']=='FRA' and 0<P[i]['rank']<=45)) and not (bd(i) and bd(i)<'1943')]
must=['Yannick Noah','Henri Leconte','Guy Forget','Cedric Pioline','Sebastien Grosjean','Fabrice Santoro','Arnaud Clement','Richard Gasquet','Jo-Wilfried Tsonga','Gael Monfils','Gilles Simon','Lucas Pouille','Ugo Humbert','Arthur Fils','Giovanni Mpetshi Perricard','Adrian Mannarino','Benoit Paire','Paul-Henri Mathieu','Michael Llodra','Julien Benneteau','Nicolas Mahut','Arthur Rinderknech','Corentin Moutet','Jeremy Chardy','Nicolas Escude','Arthur Cazaux','Alexandre Muller','Valentin Vacherot','Joao Fonseca','Jakub Mensik','Learner Tien','Jack Draper','Ben Shelton','Lorenzo Musetti','Alex De Minaur','Felix Auger-Aliassime','Nick Kyrgios','Mansour Bahrami','Carlos Alcaraz','Jannik Sinner','Ilie Nastase','Arthur Ashe']
cand+=[i for i in info if info[i]['nom'] in must and i not in cand]
W={}
def sparql(q,f):
    return json.load(open(dl('https://query.wikidata.org/sparql',f,urllib.parse.urlencode({'query':q,'format':'json'}).encode(),1.2)))['results']['bindings']
for n in range(0,len(cand),300):
    v=' '.join(f'"{i.lower()}" "{i}"' for i in cand[n:n+300])
    for b in sparql('SELECT ?id ?x ?s ?fr ?en ?t ?dob ?h WHERE { VALUES ?id {'+v+'} ?x wdt:P536 ?id; wikibase:sitelinks ?s. OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?x rdfs:label ?en FILTER(lang(?en) IN ("en","mul"))} OPTIONAL{?a schema:about ?x; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?t} OPTIONAL{?x wdt:P569 ?dob} }',D+f'wd{n}.json'):
        W[b['id']['value'].upper()]={k:x['value'] for k,x in b.items()}

ids={norm(info[i]['nom']):i for i in cand}
print('manquants',[m for m in must if norm(m) not in ids])
def score(i): return int(W[i]['s'])+1.2*P[i]['titres']+12*P[i]['gc']+(15 if 2026 in years[i] or 2025 in years[i] else 0)
sel=[ids[norm(m)] for m in must if norm(m) in ids]
for i in sorted(cand,key=score,reverse=True):
    if len(sel)>=136: break
    if i not in sel and W[i].get('t'): sel.append(i)

API='https://en.wikipedia.org/w/api.php?'
def api(f,**p):
    p.update(format='json',formatversion=2)
    return json.load(open(dl(API+urllib.parse.urlencode(p),f,pause=4)))
titles=[urllib.parse.unquote(W[i]['t']) for i in sel]
box={}
for n in range(0,len(titles),45):
    j=api(D+f'box{n}.json',action='query',prop='revisions',rvprop='content',rvslots='main',rvsection=0,redirects=1,titles='|'.join(titles[n:n+45]))
    ren={x['from']:x['to'] for x in j['query'].get('normalized',[])+j['query'].get('redirects',[])}
    pg={p['title']:p['revisions'][0]['slots']['main']['content'] for p in j['query']['pages'] if 'revisions' in p}
    for t in titles[n:n+45]:
        box[t]=pg.get(ren.get(t,t),'')
        if not box[t]:  # réponse tronquée : on redemande la page seule
            box[t]=api(D+'box_'+re.sub(r'\W','_',t)+'.json',action='parse',page=t,prop='wikitext',section=0,redirects=1).get('parse',{}).get('wikitext','')
def champ(t,k):
    m=re.search(r'\n\s*\|\s*'+k+r'\s*=[ \t]*([^\n]*)',t)
    return re.sub(r'<!--.*?-->|<ref.*?(</ref>|/>)|<ref.*','',m[1]).strip() if m else ''

# ---------- 2026 : finales et tableaux depuis Wikipédia ----------
wt=lambda f,pg:api(D+f+'.json',action='parse',page=pg,prop='wikitext',redirects=1)['parse']['wikitext']
wk=wt('wk','List of ATP number 1 ranked singles tennis players')
t26=wt('t26','2026 ATP Tour')
draws={k:wt(k,f'2026 {n} – Men\'s singles') for k,n in [('ao','Australian Open'),('rg','French Open'),('wim','Wimbledon Championships'),('uso','US Open')]}
link=lambda s:re.findall(r'\[\[([^|\]#]+)(?:\|[^\]]*)?\]\]',s)
titre2sel={urllib.parse.unquote(W[i]['t']):i for i in sel}
sched=t26[t26.index('==Schedule=='):t26.index('== Statistical information')]
A26=collections.defaultdict(collections.Counter);first26={};f26=[];semaine=''
for row in re.split(r'\n\|-[^\n]*',sched):
    m=re.search(r'\|\s*(\d{1,2} (?:Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov)[a-z]*)',row)
    if m: semaine=m[1]
    if semaine.startswith(('29 Dec','5 Jan','12 Jan')) : continue
    m=re.search(r'\[\[(2026 [^|\]]+)\|',row)
    if not m or not re.search(r'ATP (250|500|1000)|Grand Slam|Grand slam|ATP Finals',row) or re.search('United Cup|Laver|Davis|Next Gen',row[:row.find('||') if '||' in row else len(row)]): continue
    cells=row.split('||')
    cells=[c for c in re.split(r'\|\||\n\|(?!-)',row)]
    k=next((n for n,c in enumerate(cells) if m[1] in c),None)
    if k is None or len(cells)<k+3: continue
    head,ch,ru=cells[k],cells[k+1],cells[k+2]
    w,l=link(ch),link(ru)
    if len(w)!=1 or len(l)!=1: continue   # doubles ou finale non jouée
    surf=re.search(r'(Hard|Clay|Grass)\b',head)
    lv='G' if re.search(r'Grand [Ss]lam',head) else 'M' if 'ATP 1000' in head else 'F' if 'ATP Finals' in head else 'A'
    mois=dict(Dec=12,Jan=1,Feb=2,Mar=3,Apr=4,May=5,Jun=6,Jul=7,Aug=8,Sep=9,Oct=10,Nov=11)[semaine.split()[1][:3]]
    date=f'2026{mois:02d}{int(semaine.split()[0]):02d}'
    f26.append((date,m[1],lv,surf[1] if surf else '?',w[0],l[0]))
    for t,win in((w[0],1),(l[0],0)):
        i=titre2sel.get(t)
        if not i: continue
        A26[i]['finales']+=1
        if win:
            A26[i]['titres']+=1;A26[i][{'Clay':'terre','Grass':'gazon','Hard':'dur'}.get(surf[1] if surf else '','autre')]+=1
            if lv=='G': A26[i]['gc']+=1
            if lv=='M': A26[i]['m1000']+=1
            first26[i]=min(first26.get(i,'9'),date)
for k,t in draws.items():
    t=t[t.find('== Draw'):] if '== Draw' in t else t
    joue=set()
    for line in t.split('\n'):
        m=re.match(r'\|\s*RD\d-team\d+\s*=(.*)',line)
        if not m: continue
        for x in link(m[1]):
            i=titre2sel.get(x)
            if i:
                joue.add(i)
                if "'''" in m[1] and k=='rg': A26[i]['rg']+=1
    for i in joue: A26[i]['slam']+=1

# ---------- semaines n°1 ----------
tot=wk[wk.index('== Weeks at No. 1 =='):wk.index('=== Consecutive ===')]
WK={}
for row in tot.split('|-'):
    l=link(row)
    if not l: continue
    m=re.search(r'\]\]\'*\s*\|\|([^\n]*)',row)
    n=None
    if m:
        c=m[1]
        a=re.search(r'age in weeks\|(\d+)\|(\d+)\|(\d+)\}\}\s*(?:\+\s*(\d+))?',c)
        if a: n=(datetime.date(2026,12,30)-datetime.date(*map(int,a.group(1,2,3)))).days//7+int(a[4] or 0)
        else:
            d=re.search(r'\d+',re.sub(r'rowspan=\d+\|','',c)); n=int(d[0]) if d else None
    if n is None: m2=re.search(r'rowspan=\d+\|(\d+)',row); n=int(m2[1]) if m2 else prev
    prev=n;WK[{'Patrick Rafter':'Pat Rafter'}.get(l[0],l[0])]=n

# ---------- assemblage ----------
def clean(s): return re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',s).replace("'''",'').replace('&nbsp;',' ')
def hauteur(s,i):
    m=re.search(r'(?<![\d.])([12]\.\d\d)\s*\|?\s*m\b|m=([12]\.\d+)|convert\|([12]\.\d+)\|m|(?<!\d)(1\d\d|2\d\d)\s*\|?\s*cm|cm=(\d{3})|convert\|(\d{3})\|cm',s)
    if m:
        a,b,c,d,e,f=m.groups()
        return round(float(a or b or c)*100) if (a or b or c) else int(d or e or f)
    m=re.search(r'ft=(\d)\|in=(\d+)|convert\|(\d)\|ft\|(\d+)',s)
    if m: return round((int(m[1] or m[3])*12+int(m[2] or m[4]))*2.54)
    h=info[i]['ht'] or base.get(i,{}).get('height','')
    return int(h) if h and 150<int(h)<215 else None
ioc=dict(zip('FRA USA ESP SRB SUI SWE ARG GBR GER ITA AUS RUS CZE TCH AUT CRO BRA CHI ROU NED CAN BEL NOR JPN RSA POL BUL GRE DEN MON ECU PAR KAZ BIH SVK URU MEX IND CYP HUN LAT IRI GEO'.split(),
             'FR US ES RS CH SE AR GB DE IT AU RU CZ CZ AT HR BR CL RO NL CA BE NO JP ZA PL BG GR DK MC EC PY KZ BA SK UY MX IN CY HU LV IR GE'.split()))
items=[];ctrl=[]
for i in sel:
    w=W[i];t=urllib.parse.unquote(w.get('t',''));b=box.get(t,'');p=P[i];a=A26[i];v={}
    if not b: print('sans infobox',info[i]['nom']);continue
    v['titres']=p['titres']+a['titres'];v['finales']=p['finales']+a['finales'];v['gc']=p['gc']+a['gc']
    for k in ('terre','gazon','dur'): v[k]=p[k]+a[k]
    deb=min(years[i])
    s=champ(b,'singles_record')
    m=re.search(r'won\s*=\s*([\d,]+)\s*\|\s*lost\s*=\s*([\d,]+)|W\s*=\s*([\d,]+)\s*\|\s*L\s*=\s*([\d,]+)',s,re.I) or re.search(r'([\d,]+)\s*(?:–|-|\{\{ndash\}\})\s*([\d,]+)',clean(s))
    if m:
        g=[int(x.replace(',','')) for x in m.groups() if x]
        v['victoires'],v['pct']=g[0],round(100*g[0]/(g[0]+g[1]),1)
    s=champ(b,'singles_titles'); m=re.match(r'\D{0,8}?(\d+)',clean(s))
    if m:
        if int(m[1])!=v['titres']: ctrl.append((info[i]['nom'],'titres calculés',v['titres'],'infobox',int(m[1])))
        v['titres']=int(m[1])
    s=clean(champ(b,'highest_singles_ranking'));m=re.search(r'(?:No\.?|world)?\s*(\d+)',s)
    if m: v['rang']=int(m[1])
    elif p['rank']: v['rang']=p['rank']
    v['semaines']=WK.get(t,0)
    if v.get('rang')==1 and not v['semaines'] and p['rank']>1: v['rang']=p['rank']
    ancien=int((w.get('dob') or bd(i) or '1990')[:4])<1950   # carrière entamée avant l'ère Open : Wikipédia compte aussi l'amateurisme, on recalcule depuis 1968
    if ancien:
        v['titres']=p['titres'];v['victoires'],v['pct']=p['w'],round(100*p['w']/(p['w']+p['l']),1)
    if (v['semaines']>0)!=(v.get('rang')==1): ctrl.append((info[i]['nom'],'semaines/rang',v['semaines'],v.get('rang')))
    s=champ(b,'prize_money');m=re.search(r'\$\D{0,12}?([\d,]{5,})',clean(s)) or re.search(r'([\d]{1,3}(?:,\d{3})+)',s)
    mm=re.search(r'\$\s*([\d.]+)\s*million',clean(s))
    g=float(mm[1]) if mm else round(int(m[1].replace(',',''))/1e6,2) if m else 0
    if g>=0.1: v['gains']=g
    if deb>=1973: v['top10']=p['top10']
    if deb>=1991 and p['nace']>=50:
        v['aces']=p['aces'];v['acesm']=round(p['aces']/p['nace'],1)
    h=hauteur(champ(b,'height'),i)
    if h: v['taille']=h
    dob=(w.get('dob','')[:10].replace('-','')) or bd(i)
    if dob:
        v['naissance']=int(dob[:4])
        f=min(first.get(i,'9'),first26.get(i,'9'))
        if f!='9' and not ancien: v['precocite']=round((datetime.datetime.strptime(f,'%Y%m%d')-datetime.datetime.strptime(dob,'%Y%m%d')).days/365.2425,1)
    v['chelems']=len(slam[i])+a['slam']
    v['roland']=p['rg']+a['rg']
    if max(years[i])>=1990 and deb>=1986: v['m1000']=p['m1000']+a['m1000']
    elif p['m1000']+a['m1000']>0 and deb>=1984: v['m1000']=p['m1000']+a['m1000']
    v['celebrite']=int(w['s'])
    pl=clean(champ(b,'plays'))+' '
    bh=base.get(i,{})
    main='Gaucher' if re.match(r'\s*Left',pl,re.I) else 'Droitier' if re.match(r'\s*Right',pl,re.I) else {'L':'Gaucher','R':'Droitier'}.get(bh.get('hand') or info[i]['hand'],'')
    rv='une main' if re.search(r'one[- ]hand',pl,re.I) else 'deux mains' if re.search(r'two[- ]hand',pl,re.I) else {'1H':'une main','2H':'deux mains'}.get(bh.get('backhand'),'')
    ret=champ(b,'retired')
    items.append(dict(q=w['x'].split('/')[-1],nom=(lambda n:{'Novak Djoković':'Novak Djokovic','Holger Vitus Nødskov Rune':'Holger Rune','Stanislas Wawrinka':'Stan Wawrinka'}.get(n,n))(w.get('fr') or w.get('en') or info[i]['nom']),z=ioc.get(info[i]['ioc']),an=v.get('naissance'),
        actif=int(not re.search(r'\d{4}',ret) and max(years[i])>=2025),k=0,info=main+(f', revers à {rv}' if main and rv else ''),v=v,_s=int(w['s']),_t=t))
    if not items[-1]['z']: print('pays ?',info[i]['ioc'])
print('finales 2026',len(f26),collections.Counter(x[2] for x in f26))
print('écarts',ctrl)

# ---------- catégories et écriture ----------
for n,it in enumerate(sorted(items,key=lambda i:-(i['_s']+(20 if i['z']=='FR' else 0)))): it['k']=int(n<55)
for it in items:
    if 'naissance' in it['v']: it['v']['jeune']=it['v']['naissance']
SM='Tennis Masters League + Wikipédia'
U='https://github.com/Tennismylife/TML-Database'
WP='https://en.wikipedia.org/wiki/2026_ATP_Tour'
Y='décembre 2026';Y2='janvier 2026'
C=[]
def c(id,e,n,t,g,u,x,asc=0,f='',z=0,y=Y,s=SM,src=U,note=''):
    C.append(dict(id=id,e=e,n=n,t=t,g=g,u=u,x=x,s=s,y=y,src=src,asc=asc,f=f,z=z,note=note))
c('titres','🏆','Titres en simple','Circuit ATP, depuis 1968','Palmarès','titres','Nombre de tournois gagnés en simple sur le circuit principal. Les doubles et la Coupe Davis ne comptent pas.',f='titres')
c('gc','👑','Titres du Grand Chelem','Depuis 1968','Palmarès','titres','Victoires à l’Open d’Australie, Roland-Garros, Wimbledon et l’US Open, en simple.',f='gc',z=1)
c('finales','🥈','Finales disputées','Simple, depuis 1968','Palmarès','finales','Nombre de finales jouées, gagnées ou perdues, sur le circuit principal.',f='titres')
c('victoires','✅','Matchs gagnés','Simple, circuit principal','Carrière','victoires','Total des matchs de simple remportés en carrière. Les qualifications et les tournois mineurs ne comptent pas.',f='matchs',s='Wikipédia',src=WP)
c('pct','📈','Pourcentage de victoires','Matchs gagnés sur matchs joués','Carrière','%','Part des matchs de simple gagnés. On mesure la régularité, pas la longueur de la carrière.',f='pct',s='Wikipédia',src=WP)
c('semaines','🥇','Semaines numéro 1','Classement ATP depuis 1973','Classement','semaines','Nombre total de semaines passées à la première place mondiale. Zéro : le joueur n’a jamais été numéro 1.',f='rang',z=1,s='Wikipédia',src='https://en.wikipedia.org/wiki/List_of_ATP_number_1_ranked_singles_tennis_players')
c('rang','🔝','Meilleur classement','Le plus proche de la 1re place','Classement','e','Meilleur rang atteint en simple au classement ATP. Ici, le plus petit chiffre est le meilleur.',asc=1,f='rang',s='Wikipédia',src=WP)
c('terre','🧱','Titres sur terre battue','Simple, depuis 1968','Surfaces','titres','Tournois gagnés sur terre battue, la surface de Roland-Garros.',f='terre',z=1)
c('gazon','🌱','Titres sur gazon','Simple, depuis 1968','Surfaces','titres','Tournois gagnés sur herbe, la surface de Wimbledon.',f='gazon',z=1)
c('dur','🟦','Titres sur dur','Simple, depuis 1968','Surfaces','titres','Tournois gagnés sur surface dure. La moquette en salle n’est pas comptée.',f='dur',z=1)
c('top10','⚔️','Victoires sur le top 10','Joueurs débutés depuis 1973','Exploits','victoires','Matchs gagnés contre un adversaire classé dans les 10 premiers ce jour-là. Données arrêtées à janvier 2026.',f='top10',y=Y2,s='Tennis Masters League',note='Arrêté à janvier 2026.')
c('aces','🚀','Aces en carrière','Joueurs débutés depuis 1991','Service','aces','Services gagnants que l’adversaire ne touche pas, additionnés sur les matchs avec statistiques. Données arrêtées à janvier 2026.',f='aces',y=Y2,s='Tennis Masters League',note='Arrêté à janvier 2026.')
c('acesm','💥','Aces par match','Joueurs débutés depuis 1991','Service','aces','Moyenne de services gagnants par match disputé. On mesure la puissance du service. Données arrêtées à janvier 2026.',f='aces',y=Y2,s='Tennis Masters League',note='Arrêté à janvier 2026.')
c('taille','📏','Taille','Les plus grands','Profil','cm','Taille du joueur en centimètres.',f='taille',s='Wikipédia',src=WP)
c('precocite','⏱️','Premier titre le plus tôt','Âge au premier titre','Profil','ans','Âge du joueur lors de son premier tournoi gagné sur le circuit principal (date de début du tournoi). Le plus jeune est premier.',asc=1,f='precocite')
c('chelems','🎾','Grands Chelems joués','Participations au tableau final','Carrière','participations','Nombre de tournois du Grand Chelem disputés en simple depuis 1968, sans compter les qualifications.',f='chelems')
c('roland','🇫🇷','Matchs gagnés à Roland','Tableau final, depuis 1968','Surfaces','victoires','Matchs de simple gagnés à Roland-Garros, sans compter les qualifications.',f='terre')
c('m1000','💎','Titres en Masters 1000','Depuis 1990','Palmarès','titres','Victoires dans les neuf plus gros tournois après le Grand Chelem, créés en 1990.',f='gc',z=1)
c('gains','💰','Gains en tournois','Prix gagnés en carrière','Carrière','M$','Argent remporté en tournois (simple et double), en millions de dollars, sans les sponsors ni l’inflation.',f='gains',s='Wikipédia',src=WP)
c('naissance','🎩','Les plus anciens','Né le plus tôt','Profil','','Année de naissance : le plus ancien est premier.',asc=1,f='age',s='Wikidata',src='https://www.wikidata.org')
c('jeune','🐣','Les plus jeunes','Né le plus tard','Profil','','Année de naissance : le plus jeune est premier.',f='age',s='Wikidata',src='https://www.wikidata.org')
c('celebrite','🌟','Célébrité','Pages Wikipédia dans le monde','Profil','langues','Nombre de langues dans lesquelles le joueur a une page Wikipédia.',f='celebrite',s='Wikidata',src='https://www.wikidata.org')
PRE=[('te1','Classique','🎯','titres gc victoires rang terre taille precocite celebrite'),
     ('te2','Grands palmarès','🏆','gc m1000 finales semaines chelems pct gains naissance'),
     ('te3','Surfaces','🧱','terre gazon dur roland titres victoires taille rang'),
     ('te4','Puissance','🚀','aces taille top10 gazon gains pct jeune celebrite')]
def controle(items,C):
    for cat in C:
        l=sorted([(i['v'][cat['id']],i['nom']) for i in items if cat['id'] in i['v']],reverse=not cat['asc'])
        if l:
            tete=[n for v,n in l if v==l[0][0]]
            cat['x']+=f" Numéro 1 ici : {tete[0]}." if len(tete)==1 else f" En tête : {', '.join(tete[:3])}{'…' if len(tete)>3 else ''} (ex æquo)."
        print(cat['id'],len(l),f"{100*len(l)//len(items)}%",'| top',l[:7],'| fin',l[-3:])
controle(items,C)
for i in items: del i['_s'],i['_t']
assert len({i['q'] for i in items})==len(items)
json.dump(dict(items=items,cats=C,pre=[dict(id=a,n=b,e=e,k=k) for a,b,e,k in PRE]),open(D+'deck.json','w'),ensure_ascii=False,separators=(',',':'))
print('items',len(items),'connus',sum(i['k'] for i in items),'actifs',sum(i['actif'] for i in items))
