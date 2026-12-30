# suite de fus_sp.py : clubs, pays, sports, villes, écriture
def table_counts(seg):
    out={}
    j=seg.find('{|');seg=seg[j:seg.find('\n|}',j)]
    for row in re.split(r'\n\|-',seg):
        r=re.sub(r'\[\[(?:File|Image):[^\]]*\]\]|<ref[^>]*/>|<ref.*?</ref>','',row,flags=re.S)
        m=re.search(r'\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]',r)
        if not m: continue
        n=re.search(r'(?:\|\s*|\{\{center\|)(\d+)\b',r[m.end():])
        if n: out[m[1].strip()]=int(n[1])
    return out
def after(k,h):
    s=L[k];m=re.search(r'\n==+\s*'+h+r'\s*==+',s);return s[m.end():]
champ={'FR':table_counts(after('List of French football champions','Performance by club in amateur era and professional era')),
 'EN':table_counts(after('List of English football champions','List of champion clubs by titles won')),
 'ES':table_counts(after('List of Spanish football champions','Total La Liga titles won')),
 'DE':table_counts(after('List of German football champions','Performance by club')),
 'IT':table_counts(after('List of Italian football champions','Clubs') if "{|" in after('List of Italian football champions','Clubs')[:600] else after('List of Italian football champions','Performances'))}
CC={'ESP':'ES','ENG':'GB','ITA':'IT','GER':'DE','FRG':'DE','NED':'NL','POR':'PT','FRA':'FR','ROU':'RO','SCO':'GB','YUG':'RS','SCG':'RS','SRB':'RS','BEL':'BE','GRE':'GR','SWE':'SE','HUN':'HU','AUT':'AT','RUS':'RU','UKR':'UA','TUR':'TR','GDR':'DE','CZE':'CZ','TCH':'CZ','USSR':'UA','URS':'UA','SUI':'CH'}
CZ={}
def finals(k,cap):
    s=L[k];i=re.search(r'\|\+\s*'+cap+'<ref',s).start();s=s[i:s.index('\n|}',i)];win=collections.Counter();fin=set();n=0
    for row in re.split(r'\n!\s*scope=\"?row',s)[1:]:
        row=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|\{\{efn.*?\}\}','',row,flags=re.S)
        fl=list(re.finditer(r'\{\{(?:fba|fbaicon|flagicon)\|([A-Z]+)',row))
        if len(fl)<2: continue
        clubrx=r'\[\[(?![^\]]*(?:final|Stadium|File:|#))([^\]|]+)(?:\|[^\]]*)?\]\]'
        w=re.search(clubrx,row[fl[0].end():fl[1].start()]);l=re.findall(clubrx,row[fl[0].end():fl[1].start()])
        if not w or len(l)<2: print('finale ?',row[:200]);continue
        a,b_=l[0],l[-1];win[a]+=1;fin|={a,b_};CZ[a]=CC.get(fl[0][1]);CZ[b_]=CC.get(fl[1][1]);n+=1
    print(k,n,dict(win));return win,fin
c1,f1_=finals('List of European Cup and UEFA Champions League finals','European Cup and UEFA Champions League finals')
c3,f3_=finals('List of UEFA Cup and Europa League finals','UEFA Cup and Europa League finals')
cur={}
for lg,k in [('FR','2026–27 Ligue 1'),('EN','2026–27 Premier League'),('ES','2026–27 La Liga'),('IT','2026–27 Serie A'),('DE','2026–27 Bundesliga')]:
    s=L[k];m=re.search(r'\n==+\s*(Stadiums and locations|Teams)\s*==+',s);seg=s[m.end():]
    j=seg.find('{|');
    while True:
        tb=seg[j:seg.find('\n|}',j)]
        if re.search('Stadium|Venue|Ground',tb): break
        j=seg.find('{|',j+2)
    names=[]
    for row in re.split(r'\n\|-',tb):
        r=re.sub(r'\[\[(?:File|Image):[^\]]*\]\]','',row);m=re.search(r'\[\[([^\]|#]+)',r)
        if m: names.append(m[1].strip())
    cur[lg]=names;print(lg,len(names),names)
titles=f1_|f3_|{a for v in cur.values() for a in v}|{a for v in champ.values() for a,n in v.items() if n>=1}
titles=sorted(titles)
def resolve(ts):
    f=C+'redir.json';d=json.load(open(f)) if os.path.exists(f) else {}
    todo=[t_ for t_ in ts if t_ not in d]
    for i in range(0,len(todo),40):
        b_=todo[i:i+40]
        body=urllib.parse.urlencode({'action':'query','redirects':1,'format':'json','formatversion':2,'titles':'|'.join(b_)}).encode()
        for k in range(6):
            try: r=json.loads(urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php',data=body,headers={'User-Agent':'planete-huit-build/1.0'}),timeout=60).read());break
            except Exception as e: print(e);time.sleep(10*(k+1))
        time.sleep(3)
        m={x['from']:x['to'] for k_ in ('normalized','redirects') for x in r['query'].get(k_,[])}
        for t_ in b_:
            u=t_
            for _ in range(3): u=m.get(u,u)
            d[t_]=u
        json.dump(d,open(f,'w'))
    return d
RD=resolve(titles)
import hashlib
canon=sorted({RD[t_] for t_ in titles})
rows_=[]
for i in range(0,len(canon),100):
    b_=canon[i:i+100];h=hashlib.md5('|'.join(b_).encode()).hexdigest()[:8]
    rows_+=sparql('SELECT ?n ?x ?sl ?fr (GROUP_CONCAT(DISTINCT ?cc;separator=" ") AS ?z) WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?sl. OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?x wdt:P17/wdt:P297 ?cc} } GROUP BY ?n ?x ?sl ?fr'%' '.join(json.dumps(t_,ensure_ascii=False)+'@en' for t_ in b_),f'cl_{h}.json')
INF_={r['n']:r for r in rows_}
INF={t_:INF_[RD[t_]] for t_ in titles if RD[t_] in INF_}
print('clubs non résolus',[t_ for t_ in titles if t_ not in INF])
CLN={'Paris Saint-Germain':('Paris Saint-Germain',['PSG','Paris SG']),'Marseille':('Olympique de Marseille',['OM','Marseille']),'Lyon':('Olympique lyonnais',['OL','Lyon']),'Barcelona':('FC Barcelone',['Barça','Barcelone']),'Milan':('AC Milan',['Milan']),'Inter':('Inter Milan',['Inter']),'Bayern':('Bayern Munich',['Bayern']),'Monaco':('AS Monaco',['Monaco'])}
REN={'Club Atlético de Madrid':'Atlético de Madrid','BV 09 Borussia Dortmund':'Borussia Dortmund','Betis Balompié':'Real Betis','Sevilla Fútbol Club':'FC Séville','Valence CF':'FC Valence','Società Sportiva Calcio Napoli':'SSC Naples','Società Sportiva Lazio':'Lazio Rome','Villarreal Club de Fútbol':'Villarreal','Unione Sportiva Lecce':'US Lecce','Unione Sportiva Sassuolo Calcio':'US Sassuolo','Deportivo LC':'Deportivo La Corogne','Real Madrid CF':'Real Madrid','Arsenal FC':'Arsenal','Liverpool FC':'Liverpool','Chelsea FC':'Chelsea','Manchester United FC':'Manchester United','Manchester City FC':'Manchester City','Juventus FC':'Juventus','Futebol Clube do Porto':'FC Porto','SL Benfica':'Benfica Lisbonne','Torino Football Club':'Torino','Football Club de Nantes':'FC Nantes','Le Mans Football Club':'Le Mans FC','Venise Football Club':'Venise FC'}
ALL=collections.defaultdict(dict)
for t_ in titles:
    r=INF.get(t_)
    if not r or r['n'] in ('West Germany','Serbia','Lokomotive Leipzig') or re.search('Germany|Republic',r['n']): continue
    e=ALL.setdefault(r['x'],{'t':set(),'r':r});e['t'].add(t_)
for x,e in ALL.items():
    r=e['r'];n=r.get('fr') or strip(r['n'])
    al=[]
    if n in REN: al=[n];n=REN[n]
    for k,(nn,a) in CLN.items():
        if re.search(k,n) and not (k=='Milan' and 'Inter' in n) and not (k=='Monaco' and '1860' in n): al=a+[n];n=nn;break
    T_=e['t'];zz={CZ.get(t_) for t_ in T_}-{None};z=zz.pop() if zz else r.get('z','')
    lg={l for l,v in cur.items() if T_&set(v)}
    add(n,r['sl'],'club de foot',al+[strip(t_) for t_ in T_],z=z,cur=lg,c1=sum(c1.get(t_,0) for t_ in T_),c1f=any(t_ in f1_ for t_ in T_),c3=sum(c3.get(t_,0) for t_ in T_),c3f=any(t_ in f3_ for t_ in T_),
        ch={l for l,v in champ.items() if max([v.get(t_,0) for t_ in T_])>0})
seenc={}
for x in [x for x in D if x['c']=='club de foot']:
    k=norm(x['n'])
    if k not in seenc: seenc[k]=x;continue
    y=seenc[k]
    for f in ('cur','ch'): y[f]|=x[f]
    for f in ('c1','c3'): y[f]+=x[f]
    for f in ('c1f','c3f'): y[f]|=x[f]
    y['p']=max(x['p'],y['p']);D.remove(x)
CB=[x for x in D if x['c']=='club de foot']
for k in champ: print('champions',k,len(champ[k]),[x['n'] for x in CB if k in x['ch']])
print('C1',[x['n'] for x in CB if x['c1']]);print('C3',[x['n'] for x in CB if x['c3']]);print('pays ?',[x['n'] for x in CB if len(x['z'])!=2])
def cl(txt,pred,d,m): cons(txt,'club de foot',pred,d,m)
for lg,txt,d in [('FR','de Ligue 1',1),('EN','de Premier League (Angleterre)',1),('ES','de Liga (Espagne)',2),('IT','de Serie A (Italie)',2),('DE','de Bundesliga (Allemagne)',2)]:
    cl(f'Un club {txt} pour la saison 2026-2027',lambda x,lg=lg:lg in x['cur'],d,'saison')
for lg,txt,d in [('FR','de France',1),('EN','d’Angleterre',1),('ES','d’Espagne',2),('IT','d’Italie',2),('DE','d’Allemagne',2)]:
    cl(f'Un club de foot qui a déjà été champion {txt}',lambda x,lg=lg:lg in x['ch'],d,'champion')
cl('Un club qui a remporté la Ligue des champions (ou Coupe des clubs champions)',lambda x:x['c1'],1,'europe')
cl('Un club qui a joué une finale de Ligue des champions sans jamais la gagner',lambda x:x['c1f'] and not x['c1'],3,'europe')
cl('Un club qui a remporté la Ligue Europa (ou Coupe UEFA)',lambda x:x['c3'],2,'europe')
cl('Un club qui a gagné au moins deux fois la Ligue des champions',lambda x:x['c1']>=2,2,'europe')
for z,txt,d in [('FR','français',1),('IT','italien',1),('ES','espagnol',1),('DE','allemand',1)]:
    cl(f'Un club de foot {txt}',lambda x,z=z:x['z']==z or (z=='FR' and 'FR' in x['cur']),d,'nationalite')
cl('Un club de foot anglais',lambda x:x['z']=='GB' and ('EN' in x['cur'] or 'EN' in x['ch']),1,'nationalite')

# ================= PAYS
CJ=json.load(open('/tmp/w/src/countries.json'))
NM={}
ren={'CI':'Côte d’Ivoire','CD':'RD Congo','CG':'République du Congo','NG':'Nigeria'}
for c in CJ:
    c['translations']['fra']['common']=ren.get(c['cca2'],c['translations']['fra']['common']).replace("'",'’')
for c in CJ:
    fr=c['translations']['fra']['common']
    NM[c['name']['common']]=fr
NM.update({'West Germany':'Allemagne','Germany':'Allemagne','United States':'États-Unis','Czech Republic':'Tchéquie','South Korea':'Corée du Sud','DR Congo':'RD Congo','Republic of the Congo':'République du Congo','Congo':'République du Congo','Congo-Brazzaville':'République du Congo','Zaire':'RD Congo','Ivory Coast':'Côte d’Ivoire','Soviet Union':'URSS','Czechoslovakia':'Tchécoslovaquie','Yugoslavia':'Yougoslavie','England':'Angleterre','Scotland':'Écosse','Wales':'Pays de Galles','Northern Ireland':'Irlande du Nord','Republic of Ireland':'Irlande','Great Britain':'Royaume-Uni','United Kingdom':'Royaume-Uni','United Arab Republic':'Égypte','Netherlands':'Pays-Bas','Australasia':'Australie'})
code={'FRG':'West Germany','GER':'Germany','ITA':'Italy','BRA':'Brazil','ARG':'Argentina','URU':'Uruguay','ENG':'England','FRA':'France','ESP':'Spain','NED':'Netherlands','HUN':'Hungary','TCH':'Czechoslovakia','SWE':'Sweden','CRO':'Croatia','POR':'Portugal','URS':'Soviet Union','YUG':'Yugoslavia','DEN':'Denmark','GRE':'Greece','BEL':'Belgium','CZE':'Czech Republic','USA':'United States','CAN':'Canada','MEX':'Mexico','JPN':'Japan','KOR':'South Korea','RSA':'South Africa','RUS':'Russia','QAT':'Qatar','CHI':'Chile','SUI':'Switzerland','AUT':'Austria','POL':'Poland','NZL':'New Zealand','AUS':'Australia','WAL':'Wales','SCO':'Scotland','IRE':'Ireland','SRB':'Serbia','PHI':'Philippines','LTU':'Lithuania','EGY':'Egypt','CMR':'Cameroon','NGA':'Nigeria','GHA':'Ghana','SEN':'Senegal','CIV':'Ivory Coast','ALG':'Algeria','MAR':'Morocco','TUN':'Tunisia','SUD':'Sudan','ETH':'Ethiopia','COD':'DR Congo','ZAI':'Zaire','CGO':'Congo','ZAM':'Zambia','COG':'Congo','UAR':'United Arab Republic','GBR':'Great Britain','SER':'Serbia','SAF':'South Africa','ROU':'Romania','PAR':'Paraguay','PER':'Peru','BOL':'Bolivia','COL':'Colombia','ECU':'Ecuador','VEN':'Venezuela','QAT':'Qatar','ISL':'Iceland','NOR':'Norway','FIN':'Finland','CUB':'Cuba','CHN':'China','IND':'India','PHL':'Philippines'}
def F(*a):return {NM.get(x,x) for x in a}
# listes (vainqueurs / finalistes / hôtes) extraites des tableaux « performances par pays »
def perf(k,h):
    s=L[k];m=re.search(r'\n==+\s*'+h+r'\s*==+',s,re.I)
    if not m: print('section absente',k,h,re.findall(r'\n==+\s*(.*?)\s*==+',s));return {}
    seg=s[m.end():];j=seg.find('{|');seg=seg[j:seg.find('\n|}',j)];out={}
    for row in re.split(r'\n\|-',seg):
        r=re.sub(r'\[\[(?:File|Image):[^\]]*\]\]|<ref[^>]*/>|<ref.*?</ref>','',row,flags=re.S)
        m2=re.search(r'\{\{(?:fb|fbu|ru|bk|hb|nft|flagdeco|flag|fba|davis)\|([^|}]+)',r,re.I) or re.search(r'\[\[(?:[^\]|]*\|)?([^\]]+?)\]\]',r)
        if not m2: continue
        n=code.get(m2[1].strip(),m2[1].strip())
        if re.match(r'[^\n]*\n[|!]\s*(?:[^|\n{\[]*\|)?\s*[—–-]\s*\n',r[m2.end()-0:].split('}}',1)[-1]): out[NM.get(n,n)]=0;continue
        nums=re.search(r'\n?[|!]\s*(?:[^|\n{\[]*\|)?\s*(?:\{\{center\|)?\'*(\d+)',r[m2.end():].split('}}',1)[-1])
        out[NM.get(n,n)]=int(nums[1]) if nums else None
    return out
def show(n,d): print(n,d);return d
P_={'wc':show('wc',perf('List of FIFA World Cup finals','Results')),
 'euro':show('euro',perf('List of UEFA European Championship finals','Results by nation')),
 'copa':show('copa',perf('List of Copa América finals','(?:Results by nation|Performance by nation|Performances by nation|Performances|Winners)')),
 'can':show('can',perf('List of Africa Cup of Nations finals','(?:Results by nation|Performance by nation|Performances)')),
 'rugby':show('rugby',perf('List of Rugby World Cup finals','(?:Results by nation|Performance by nation|Performances|Performance of nations)')),
 'davis':show('davis',perf('List of Davis Cup champions','Victories by team')),
 }
def champions(k,h,tpl):
    s=L[k];i=s.index('=='+h+'==');s=s[i:s.index('\n|}',i)];out=collections.Counter()
    for row in re.split(r'\n\|-',s):
        m=re.search(r'\{\{'+tpl+r'\|([^|}]+)',row)
        if m:
            n=code.get(m[1].strip(),m[1].strip());out[NM.get(n,n)]+=1
    print(k,dict(out));return dict(out)
P_['bask']=champions('FIBA Basketball World Cup','Summary','bk-big')
P_['bask'].pop('Russie',None) # 1998 : champion = Yougoslavie (autre modèle dans le tableau), la Russie était finaliste
P_['hand']=champions("IHF World Men's Handball Championship",'Tournaments','hb-big')
exec(open('/tmp/w/build/fus_sp3.py').read())
