# villes (exec dans dico_geo_build.py)
_n=norm; _q=q
exec(open('/tmp/w/build/dico_geo_cities.py').read())
norm=_n; q=_q
capq=json.load(open('/tmp/w/build/data/fusgeo/capq.json'))
deck=json.load(open('/tmp/w/src/vil/deck.json'))['items']; DK={x['q']:x for x in deck}
NE=[f['properties'] for f in json.load(open('/tmp/w/src/vil/ne.geojson'))['features']]
NEQ={p['WIKIDATAID']:p for p in NE if p.get('WIKIDATAID')}
def near_iso(co):
    p=min(NE,key=lambda p:(p['LONGITUDE']-co[0])**2+(p['LATITUDE']-co[1])**2)
    return p['ISO_A2']
DROPN=re.compile(r"arrondissement|aéroport|tenochtitlan|^mont du temple|district|^(préfecture|district|métropole|parc|région)\b|Métropole$|Times Square|Kurdistan|^Grand(e)? (Londres|Paris)|Giurtelecu|conurbation|^Cité de Londres",re.I)
frcities={qid(r['i']) for r in L('frcom')}
capqs={}
for key,qq in capq.items():
    iso,name=key.split('|'); name=name.replace('Ramallah (siège du gouvernement)','Ramallah')
    capqs[qq]=(iso,name)
    if qq not in C and qq in info:
        r=info[qq]; C[qq]=dict(q=qq,n=label(r),s=int(r['s']),pop=int(float(r.get('pop',0))),cs=r.get('cs','').split(),ts=[],co=r.get('coord'),e=r.get('e'),why='cap')
sel=[]
for qq,c in C.items():
    d=DK.get(qq); n=d['nom'] if d else (capqs[qq][1] if qq in capqs else c['n'])
    if not n or (qq not in capqs and not d and (DROPN.search(n) or BAD.match(n))): continue
    r=info.get(qq,{})
    co=coordp(c.get('co')) or ((d['p'][0],d['p'][1]) if d else None)
    if not co: continue
    cs=[capqs[qq][0]] if qq in capqs else ([d['z']] if d else r.get('cs','').split())
    if not cs:
        cs=[NEQ[qq]['ISO_A2'] if qq in NEQ else near_iso(co)]
    if len(cs)>1:
        k=near_iso(co); cs=[k] if k in cs else cs
    s=int(r.get('s') or c['s'] or (d and d['v']['celeb']) or 1)
    agg=max(NEQ.get(qq,{}).get('POP_MAX',0), (d['v'].get('agglo') or 0) if d else 0)
    sel.append(dict(q=qq,n=n,s=s,cs=cs,co=co,agg=agg,pop=c['pop'],e=r.get('e') or '',why=c['why']))
_nocs=[x['q'] for x in sel if x['q'] not in capqs and x['q'] not in DK and not info.get(x['q'],{}).get('cs')]
for r in batch('p17nl',_nocs,'SELECT ?i ?c WHERE { VALUES ?i {IDS} ?i wdt:P17 ?c. VALUES ?c {wd:Q55 wd:Q29999} }',300):
    for x in sel:
        if x['q']==qid(r['i']): x['cs']=['NL']
# alias français (cache)
alts=collections.defaultdict(list)
for r in batch('altcity',[x['q'] for x in sel],ALT,300): alts[qid(r['i'])].append(r['a'])
def okal(a,n): return 3<=len(a)<=28 and not re.search(r'[0-9,()\[\]/]',a) and all(unicodedata.name(ch,'').startswith('LATIN') for ch in a if ch.isalpha()) and norm(a)!=norm(n)
ALV={'Pékin':['Beijing'],'Kiev':['Kyiv'],'Mumbai':['Bombay'],'Calcutta':['Kolkata'],'Madras':['Chennai'],'Bengaluru':['Bangalore'],'Rangoun':['Yangon'],'Pusan':['Busan'],'Canton':['Guangzhou'],'Hô-Chi-Minh-Ville':['Saigon'],'Dacca':['Dhaka'],'Bénarès':['Varanasi'],'Cherbourg-en-Cotentin':['Cherbourg'],'Évry-Courcouronnes':['Évry'],'Saint-Denis de La Réunion':['Saint-Denis'],'La Mecque':['Mecque']}
CITY=[]; byname={}
sel.sort(key=lambda x:(x['q'] not in capqs,x['q'] not in DK,-x['s']))
for x in sel:
    n=cap(re.sub(r' \((ville|commune|Brésil)\)$','',x['n'])); iso=x['cs'][0]
    al=[a for a in ALV.get(n,[])]+[a for a in alts.get(x['q'],[]) if okal(a,n)][:3]
    if x['e'] and okal(x['e'],n) and not re.search(r' (City|District)$',x['e']): al.insert(0,x['e'])
    k=norm(n)
    if x['q'] in capqs:
        i=CAPK.get(k,PAYSK.get(k,CAPK.get({'santiagoduchili':'santiago'}.get(k))))
        if i is None: print('capitale sans index',n); continue
        D[i]['al']+= [a for a in al[:3] if a not in D[i]['al'] and (norm(a),D[i]['c']) not in IX]
        x.update(i=i); CITY.append(x); byname[k]=x; continue
    if k in byname:
        o=byname[k]
        if abs(o['co'][0]-x['co'][0])+abs(o['co'][1]-x['co'][1])<0.6: continue
        if x['s']<35 or iso not in PNAME: continue
        n='%s (%s)'%(n,PNAME[iso]); k=norm(n)
        if k in byname: continue
    elif k in CAPK: continue
    if n in ('Salvador','Grenade'): n={'Salvador':'Salvador de Bahia','Grenade':'Grenade (Espagne)'}[n]; k=norm(n)
    x['i']=add(n,x['s'],'ville',al[:4]); x['n']=n; CITY.append(x); byname[k]=x
    if n.startswith('Saint-'): D[x['i']]['al'].append('St'+n[5:])
exec(open('/tmp/w/build/dico_geo_extra.py').read())
for n,t,x in extras_('ville'):
    co=coordp(x.get('coord'))
    if not co: continue
    cs=x.get('cs','').split() or [near_iso(co)]
    if len(cs)>1: cs=[near_iso(co)] if near_iso(co) in cs else cs
    if norm(n) in byname or norm(t) in byname or any(y['q']==qid(x['i']) for y in CITY): continue
    if norm(n) in CAPK or norm(n) in PAYSK: n=t if t!=n else None
    if not n: continue
    i=add(n,int(x['s']),'ville')
    y=dict(q=qid(x['i']),n=n,s=int(x['s']),cs=cs,co=co,agg=0,pop=0,e='',why='extra',i=i); CITY.append(y); byname[norm(n)]=y
if 'cluny' not in byname:
    i=add('Cluny',60,'ville'); y=dict(q=None,n='Cluny',s=60,cs=['FR'],co=(4.659,46.434),agg=0,pop=0,e='',why='extra',i=i); CITY.append(y); byname['cluny']=y
def cty(t,d,pred): q(t,'ville',d,[x['i'] for x in CITY if pred(x)])
# métros : liste Wikipédia + compléments
def rawwp(n): return open('/tmp/w/build/data/fusgeo/wp_'+n+'.txt').read()
ms=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',rawwp('List_of_metro_systems'),flags=re.S)
ms=re.sub(r'\{\{(refn|efn|cvt)[^{}]*\}\}','',ms); tb=ms[ms.index('{|',ms.index('==List')):]; tb=tb[:tb.index('\n|}')]
MET=[]; ctry=None
for row in tb.split('\n|-'):
    cells=[l for l in row.split('\n') if l.startswith('|')]
    links=[re.findall(r'\[\[([^]|]+)\|?([^]]*)\]\]',c) for c in cells]
    f=next(((k,m.group(1)) for k,c in enumerate(cells) for m in [re.search(r'\{\{flag[^|]*\|([^}|]+)',c)] if m),None)
    if f and f[0]>0: ctry=f[1]; l=links[f[0]-1]
    else: l=links[1] if len(links)>1 else []
    if l: MET.append((l[0][1] or l[0][0],ctry))
EN={v['name']['common']:k for k,v in MC.items()}; EN.update({'Czech Republic':'CZ','Turkey':'TR','United States':'US','United Kingdom':'GB','South Korea':'KR','North Korea':'KP','Hong Kong':'HK'})
def en(s): return norm(re.sub(r',.*| \(.*\)| City$','',s))
MN={(en(m),EN.get(c)) for m,c in MET}; MNN={en(m) for m,c in MET if not EN.get(c)}
MX=set(map(norm,['Paris','Marseille','Lyon','Lille','Toulouse','Rennes','Séville','Valence (Espagne)','Porto','Francfort','Francfort-sur-le-Main','Naples','Bruxelles','New Delhi','Kiev','Washington','New York','Caracas','Saint-Pétersbourg','Mexico','Pékin','Londres','Moscou','Tokyo','Séoul','Shanghai','Hong Kong','Singapour','Montréal','Toronto','Vancouver','Chicago','Boston','Los Angeles','San Francisco','Philadelphie','Atlanta','Miami','Baltimore','Cleveland','Berlin','Hambourg','Munich','Nuremberg','Vienne','Madrid','Barcelone','Bilbao','Lisbonne','Rome','Milan','Turin','Gênes','Brescia','Catane','Athènes','Thessalonique','Istanbul','Ankara','Izmir','Adana','Bursa','Sofia','Bucarest','Budapest','Prague','Varsovie','Stockholm','Oslo','Copenhague','Helsinki','Amsterdam','Rotterdam','Glasgow','Newcastle','Lausanne','Minsk','Kharkiv','Dnipro','Nijni Novgorod','Novossibirsk','Samara','Iekaterinbourg','Kazan','Tbilissi','Erevan','Bakou','Tachkent','Almaty','Téhéran','Mashhad','Ispahan','Chiraz','Tabriz','Dubaï','Doha','Riyad','La Mecque','Le Caire','Alger','Lagos','Delhi','Mumbai','Calcutta','Madras','Bengaluru','Hyderabad','Jaipur','Kochi','Lucknow','Nagpur','Pune','Ahmedabad','Agra','Lahore','Dacca','Bangkok','Kuala Lumpur','Jakarta','Manille','Hanoï','Hô-Chi-Minh-Ville','Taipei','Kaohsiung','Osaka','Nagoya','Yokohama','Sapporo','Kobe','Kyoto','Fukuoka','Sendai','Pusan','Daegu','Incheon','Daejeon','Gwangju','Pyongyang','Canton','Shenzhen','Tianjin','Chongqing','Chengdu','Wuhan','Nanjing','Hangzhou','Xi\'an','Shenyang','Suzhou','Dalian','Qingdao','Harbin','Changchun','Kunming','Zhengzhou','Changsha','Ningbo','Wuxi','Nanchang','Fuzhou','Xiamen','Hefei','Nanning','Guiyang','Ürümqi','Dongguan','Foshan','Sydney','Saint-Domingue','Panama','San Juan','Santiago du Chili','Santiago','Buenos Aires','São Paulo','Rio de Janeiro','Brasilia','Belo Horizonte','Porto Alegre','Recife','Fortaleza','Salvador','Lima','Medellín','Quito','Monterrey','Guadalajara','La Haye']))
NOMET={'Astana','Hiroshima'}
def metro(x):
    if x['n'] in NOMET or '(Chine)' in x['n'] or (x['n']=='Kōchi' and x['cs'][0]=='JP'): return False
    k=norm(re.sub(r' \(.*\)','',x['n']))
    if norm(x['n']) in MX: return True
    for nm in (x['e'],x['n']):
        e=en(nm)
        if e and ((e,x['cs'][0]) in MN or e in MNN): return True
    return False
def CT(x): return {CN[c] for c in conts(x['cs'],x['co'])}
cty("Une ville qui a un métro",1,metro)
cty("Une ville d'Europe qui a un métro",2,lambda x:'Europe' in CT(x) and metro(x))
cty("Une ville d'Asie qui a un métro",2,lambda x:'Asie' in CT(x) and metro(x))
M5=set(map(norm,['Tokyo','Delhi','New Delhi','Shanghai','Pékin','Mumbai','Osaka','São Paulo','Mexico','Le Caire','Dacca','New York','Karachi','Buenos Aires','Calcutta','Istanbul','Chongqing','Lagos','Manille','Rio de Janeiro','Tianjin','Kinshasa','Canton','Los Angeles','Moscou','Shenzhen','Lahore','Bengaluru','Paris','Bogota','Jakarta','Madras','Lima','Bangkok','Séoul','Nagoya','Hyderabad','Londres','Téhéran','Chicago','Chengdu','Nanjing','Wuhan','Hô-Chi-Minh-Ville','Luanda','Ahmedabad','Kuala Lumpur',"Xi'an",'Hong Kong','Dongguan','Hangzhou','Foshan','Shenyang','Riyad','Bagdad','Santiago du Chili','Santiago','Surat','Madrid','Suzhou','Pune','Harbin','Houston','Dallas','Toronto','Dar es Salam','Miami','Belo Horizonte','Singapour','Philadelphie','Atlanta','Barcelone','Khartoum','Saint-Pétersbourg','Washington','Qingdao','Dalian','Abidjan','Nairobi','Johannesburg','Hanoï','Boston','Guadalajara','Addis-Abeba','Zhengzhou','Jinan']))
M10=set(map(norm,['Tokyo','Delhi','New Delhi','Shanghai','Pékin','Mumbai','Osaka','São Paulo','Mexico','Le Caire','Dacca','New York','Karachi','Buenos Aires','Calcutta','Istanbul','Chongqing','Lagos','Manille','Rio de Janeiro','Tianjin','Kinshasa','Canton','Los Angeles','Moscou','Shenzhen','Lahore','Bengaluru','Paris','Bogota','Jakarta','Madras','Lima','Bangkok','Séoul','Londres','Téhéran','Chengdu','Hyderabad']))
cty("Une ville de plus de 5 millions d'habitants (banlieue comprise)",2,lambda x:x['agg']>=5e6 or norm(x['n']) in M5)
cty("Une ville de plus de 10 millions d'habitants (banlieue comprise)",2,lambda x:x['agg']>=1e7 or norm(x['n']) in M10)
for ct,t in (('Europe',"Une ville d'Europe"),('Asie',"Une ville d'Asie"),('Afrique',"Une ville d'Afrique"),('Amériques',"Une ville d'Amérique"),('Océanie',"Une ville d'Océanie")):
    cty(t,1 if ct!='Océanie' else 2,lambda x:ct in CT(x))
DOM=S('FR RE GP MQ GF YT PF NC PM BL MF WF')
cty("Une ville française (outre-mer compris)",1,lambda x:x['cs'][0] in DOM)
for z,t,d in (('US',"Une ville des États-Unis",1),('ES',"Une ville d'Espagne",1),('IT',"Une ville d'Italie",1),('DE',"Une ville d'Allemagne",1),('GB',"Une ville du Royaume-Uni",1),('CN',"Une ville de Chine",2),('JP',"Une ville du Japon",2),('IN',"Une ville d'Inde",2),('BR',"Une ville du Brésil",2),('RU',"Une ville de Russie",2),('CA',"Une ville du Canada",2),('MX',"Une ville du Mexique",2),('BE',"Une ville de Belgique",2),('CH',"Une ville de Suisse",2),('MA',"Une ville du Maroc",2),('DZ',"Une ville d'Algérie",2),('AU',"Une ville d'Australie",2),('PL',"Une ville de Pologne",3),('NL',"Une ville des Pays-Bas",2),('GR',"Une ville de Grèce",3),('TR',"Une ville de Turquie",3),('AR',"Une ville d'Argentine",3),('EG',"Une ville d'Égypte",3)):
    cty(t,d,lambda x:x['cs'][0]==z or (z=='NL' and x['n'] in ('La Haye','Rotterdam','Amsterdam')))
cty("Une ville située dans l'hémisphère sud",2,lambda x:x['co'][1]<0)
cty("Une ville située entre les deux tropiques",3,lambda x:abs(x['co'][1])<23.44)
JO=set(map(norm,['Athènes','Paris','Londres','Saint-Louis','Saint-Louis (Missouri)','Stockholm','Anvers','Amsterdam','Los Angeles','Berlin','Helsinki','Melbourne','Rome','Tokyo','Mexico','Munich','Montréal','Moscou','Séoul','Barcelone','Atlanta','Sydney','Pékin','Rio de Janeiro','Chamonix-Mont-Blanc','Saint-Moritz','Lake Placid','Garmisch-Partenkirchen','Oslo',"Cortina d'Ampezzo",'Squaw Valley','Innsbruck','Grenoble','Sapporo','Sarajevo','Calgary','Albertville','Lillehammer','Nagano','Salt Lake City','Turin','Vancouver','Sotchi','PyeongChang','Milan']))
cty("Une ville qui a accueilli des Jeux olympiques (été ou hiver, jusqu'en 2026)",2,lambda x:norm(x['n']) in JO)
prefq={qid(r['c']) for r in L('prefs') if re.fullmatch(r'\d\d|2[AB]|97[12346]',r['code'])}
cty("Une préfecture de département français",2,lambda x:(x['q'] in prefq and x['cs'][0] in DOM) or x['n']=='Paris')
