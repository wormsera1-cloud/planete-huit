# ================= anciennes classes reprises telles quelles (pays, villes, équipes NBA, écuries) avec leurs questions
OM={}
for x in g['D']:
    if x['c']=='pays' and x['n']=='Pays-Bas': x['p']=345
    if x['c'] in('pays','ville','équipe NBA','écurie de F1'): OM[id(x)]=keep(x)
for q in g['Q']:
    if q['c'] in('pays','ville','équipe NBA','écurie de F1'): Q.append(dict(t=q['t'],c=q['c'],d=q['d'],a=[OM[id(g['D'][i])] for i in q['a']]))
CJ=json.load(open('/tmp/w/src/countries.json'))
PFR={c['cca2']:c['translations']['fra']['common'].replace("'",'’') for c in CJ}
# ================= CLUBS
CZQ={r['x']:r['c'] for r in loadr('cz.json')};CZQ['Q55']='NL';CZQ['Q29999']='NL'
UK={}
for r in loadr('uk_nations.json'): UK.setdefault(r['c'],set()).add(r['n'])
CI=collections.defaultdict(lambda:collections.defaultdict(set))
for r in loadr('f_club_*.json'): CI[r['c']][r['k']].add(r['v'])
world={}
for r in loadr('clubs_world.json')+loadr('clubs_fr8.json'):
    e=world.setdefault(r['c'],dict(r,z=set()))
    if r.get('z','').startswith('Q'): e['z'].add(CZQ.get(r['z'],''))
ALC={'Q483020':['PSG','Paris SG','Paris'],'Q132885':['OM','Marseille'],'Q704':['OL','Lyon'],'Q180305':['Monaco','ASM'],'Q19521':['ASSE','Saint-Étienne','Sainté','Les Verts'],'Q172476':['Bordeaux','Girondins'],'Q192071':['Nantes','Les Canaris'],'Q19516':['LOSC','Lille'],'Q19509':['Rennes','SRFC'],'Q185163':['Nice','OGCN'],'Q191843':['Lens','RCL','Sang et Or'],'Q19518':['TFC','Téfécé','Toulouse'],'Q19513':['MHSC','Montpellier'],'Q126334':['Strasbourg','Racing','RCSA'],'Q48911':['Lorient','FCL','Les Merlus'],'Q208228':['Reims'],'Q218372':['Brest','SB29'],'Q193377':['Caen','SMC'],'Q328658':['Le Havre','HAC'],'Q208399':['Bastia','SCB'],'Q845137':['Angers','SCO'],'Q459148':['Guingamp','EAG'],'Q501693':['Troyes','ESTAC'],'Q19523':['Nancy','ASNL'],
'Q7156':['Barça','Barcelone','Barca'],'Q8682':['Real','Le Real'],'Q8701':['Atlético','Atleti'],'Q1422':['Juve','Juventus Turin'],'Q1543':['Milan','Milan AC'],'Q631':['Inter','Internazionale'],'Q15789':['Bayern'],'Q41420':['BVB','Dortmund'],'Q18656':['Man United','Man U','MU'],'Q50602':['Man City'],'Q18741':['Spurs'],'Q81888':['Ajax'],'Q75729':['Sporting','Sporting Portugal','Sporting Lisbonne'],'Q170703':['Boca'],'Q15799':['River'],'Q9617':['Gunners'],'Q1130849':['Reds']}
def shorten(n):
    s=re.sub(r'\b(Football Club|Fußball-Club|Futebol Clube|Club de Fútbol|Fútbol Club|Calcio|Association Sportive)\b','',n)
    return ' '.join(s.split()).strip(' -')
def clubal(q,r):
    ci=CI.get(q,{})
    al=[v for v in (r.get('en'),r.get('mul')) if v and latin(v)]+ALC.get(q,[])
    al+=sorted((v for v in ci.get('al',()) if latin(v) and 2<len(v)<28),key=len)[:3]
    return al
oldC={x['qid'].rsplit('/',1)[-1]:x for x in g['D'] if x['c']=='club de foot'}
CLB={}
def nation(q,z):
    if z!='GB': return None
    n=UK.get(q,set())
    return 'ENG' if 'Q21' in n else 'SCT' if 'Q22' in n else 'WLS' if 'Q25' in n else 'NIR' if 'Q26' in n else None
def addal(e,al):
    seen={norm(e['n'])}|{norm(a) for a in e['al']}
    for a in al:
        if norm(a) not in seen: e['al'].append(a);seen.add(norm(a))
for q,x in oldC.items():
    e=keep(x);e['q']=q;CLB[q]=e
    r=world.get(q,{})
    addal(e,clubal(q,r)); e['al']=e['al'][:5]
    e['nat']=nation(q,e['z']) or ('ENG' if e['z']=='GB' and ('EN' in e['cur'] or 'EN' in e['ch']) else None)
    e['fr']=e['z']=='FR' or 'FR' in e['cur']
    for a in ALC.get(q,[]): addal(e,[a])
for q,r in world.items():
    if q in CLB: continue
    n=r.get('fr') or r.get('mul') or r.get('en')
    if not n or not latin(n): n=r.get('en') or n
    if not n or not latin(n): continue
    n=re.sub(r'\s*\(.*\)$','',n)
    if re.search(r'féminin|Women|Ladies|Frauen|Femen',n): continue
    z=sorted(r['z']-{''})
    z='FR' if 'FR' in z else 'GB' if 'GB' in z else z[0] if z else ''
    al=[]
    if len(shorten(n))>3 and norm(shorten(n))!=norm(n): al.append(shorten(n))
    e=add('club de foot',n,int(r['s']),[],q=q,z=z,cur=set(),c1=0,c1f=False,c3=0,c3f=False,ch=set(),nat=nation(q,z),fr=z=='FR')
    addal(e,al+clubal(q,r));e['al']=e['al'][:2];CLB[q]=e
for r in loadr('extra_clubs.json'):
    if r['x'] in CLB: continue
    n=lab(r) if False else (r.get('fr') or r.get('mul') or r.get('en'))
    n=re.sub(r'\s*\(.*\)$','',n);z=r.get('z','')
    e=add('club de foot',n,int(r['s']),[],q=r['x'],z=z,cur=set(),c1=0,c1f=False,c3=0,c3f=False,ch=set(),nat=None,fr=z=='FR')
    addal(e,[a for a in (r.get('en'),r['n']) if a]+ALC.get(r['x'],[]));e['al']=[re.sub(r'\s*\(.*\)$','',a) for a in e['al']][:3];CLB[r['x']]=e
for x in CLB.values():
    for k,v in (('Chamois niortais','Niort'),('Girona','Gérone'),('Boca','Boca'),('Arlésien','Arles-Avignon'),('Vitória','Guimarães'),('San Lorenzo','San Lorenzo')):
        if k.lower() in x['n'].lower(): x['al'].append(v)
CB=list(CLB.values());print('clubs',len(CB),'français',sum(x['fr'] for x in CB),'anglais',sum(x['nat']=='ENG' for x in CB),'sans pays',sum(not x['z'] for x in CB))
ONAT={'Un club de foot français','Un club de foot italien','Un club de foot espagnol','Un club de foot allemand','Un club de foot anglais'}
for q in g['Q']:
    if q['c']=='club de foot' and q['t'] not in ONAT:
        Q.append(dict(t=q['t'],c=q['c'],d=q['d'],a=[CLB[g['D'][i]['qid'].rsplit('/',1)[-1]] for i in q['a'] if g['D'][i]['qid'].rsplit('/',1)[-1] in CLB]))
def cl(t,pred,d): cons(t,'club de foot',pred,d)
cl('Un club de foot français',lambda x:x['fr'],1)
cl('Un club de foot français qui n’a jamais été champion de France',lambda x:x['fr'] and 'FR' not in x['ch'],3)
cl('Un club de foot anglais',lambda x:x['nat']=='ENG',1)
cl('Un club de foot écossais',lambda x:x['nat']=='SCT',3)
for z,txt,d in [('IT','italien',1),('ES','espagnol',1),('DE','allemand',1),('PT','portugais',2),('NL','néerlandais',2),('BE','belge',2),('BR','brésilien',2),('AR','argentin',2),('TR','turc',3),('CH','suisse',3),('US','américain',3)]:
    cl(f'Un club de foot {txt}',lambda x,z=z:x['z']==z,d)
# ================= SPORTS
from dico_sp_sports import EXTRA
sw={r['n']:int(r['s']) for r in loadr('sports_extra.json')}
for x in g['D']:
    if x['c']=='sport':
        e=keep(x)
        if e['n']=='Hockey sur glace': e['tr']='bgq'
have={norm(a) for x in D if x['c']=='sport' for a in [x['n']]+x['al']}
for n,pg,tr,al in EXTRA:
    if norm(n) in have: continue
    add('sport',n,sw.get(pg,20),[a for a in al.split(',') if a],tr=tr,e=False,w=False)
def sp(t,pred,d,mini=6): cons(t,'sport',pred,d,mini)
sp('Un sport au programme des Jeux olympiques d’hiver 2026',lambda x:x['w'],1)
sp('Un sport au programme des Jeux olympiques de Paris 2024',lambda x:x['e'],1)
sp('Un sport collectif qui se joue avec un ballon ou une balle',lambda x:'b' in x['tr'] and 'q' in x['tr'],1)
sp('Un sport qui se joue avec une raquette',lambda x:'r' in x['tr'] or x['n']=='Pelote basque',2)
sp('Un sport de combat',lambda x:'c' in x['tr'],1)
sp('Un sport qui se pratique dans l’eau ou sur l’eau',lambda x:'e' in x['tr'],2)
# ================= RUGBY
def lab(r):
    n=r.get('fr') or r.get('mul') or r.get('en') or ''
    if not latin(n): n=r.get('en') or ''
    return re.sub(r'\s*\(.*\)$','',n) if latin(n) else ''
RG={}
def rug(f,flag):
    for r in loadr(f):
        n=lab(r)
        if not n or re.fullmatch(r'Q\d+',n): continue
        e=RG.get(r['p'])
        if not e:
            e=RG[r['p']]=add('rugbyman',n,int(r['s']),[r['en']] if r.get('en') and norm(r['en'])!=norm(n) and latin(r['en']) else [],nt=set(),y=0,q=r['p'])
        e['nt'].add(flag)
        if r.get('y'): e['y']=int(r['y'])
for f,k in [('rug_fr_all.json','FR'),('rug_New.json','NZ'),('rug_South.json','ZA'),('rug_England.json','ENG'),('rug_int.json','x')]: rug(f,k)
for r in loadr('extra_rugby.json'):
    n=lab(r)
    if not n: continue
    e=RG.get(r['x'])
    if not e: e=RG[r['x']]=add('rugbyman',n,int(r['s']),[],nt=set(),y=0,q=r['x'])
    e['nt'].add('FR')
    if r.get('y'): e['y']=int(r['y'])
print('rugbymen',len(RG),'XV de France',sum('FR' in x['nt'] for x in RG.values()))
def rg(t,pred,d): cons(t,'rugbyman',pred,d)
rg('Un rugbyman qui a joué avec le XV de France',lambda x:'FR' in x['nt'],1)
rg('Un joueur du XV de France né avant 1970',lambda x:'FR' in x['nt'] and 0<x['y']<1970,2)
rg('Un joueur du XV de France né en 1995 ou après',lambda x:'FR' in x['nt'] and x['y']>=1995,2)
rg('Un All Black (équipe de Nouvelle-Zélande de rugby)',lambda x:'NZ' in x['nt'],2)
rg('Un Springbok (équipe d’Afrique du Sud de rugby)',lambda x:'ZA' in x['nt'],3)
rg('Un rugbyman qui a joué avec l’équipe d’Angleterre',lambda x:'ENG' in x['nt'],3)
# ================= CYCLISME
TL={}
for r in loadr('tdfw*.json'):
    e=TL.setdefault(r['p'],dict(r,sps=set()));e['sps'].add(r.get('sp'))
CY={}
def cyc(q,r,**k):
    n=lab(r)
    if not n or n=='non attribué': return None
    e=CY.get(q)
    if not e: e=CY[q]=add('cycliste',n,int(r['s']),[r['en']] if r.get('en') and latin(r['en']) and norm(r['en'])!=norm(n) else [],tdf=set(),fr=False,be=False,q=q)
    return e
for r in loadr('tdf_yellow.json'):
    if r['w'] in TL:
        e=cyc(r['w'],TL[r['w']])
        if e: e['tdf'].add(int(r['y']));e['fr']|='Q142' in TL[r['w']]['sps'];e['be']|='Q31' in TL[r['w']]['sps']
for r in loadr('cyc_fr.json'):
    e=cyc(r['p'],r)
    if e: e['fr']=True
for r in loadr('cyc_int.json'):
    e=cyc(r['p'],r)
    if e and e['n']=='Lance Armstrong': e['tdf']|={1999}   # titres annulés : réponse défendable, acceptée
for x in CY.values():
    for a,b_ in [('Christopher Froome','Chris Froome'),('Bernard Hinault','Le Blaireau'),('Raymond Poulidor','Poupou'),('Eddy Merckx','Le Cannibale'),('Tadej Pogačar','Pogi')]:
        if x['n'] in(a,b_) and b_ not in x['al']: x['al'].append(b_)
print('cyclistes',len(CY),'vainqueurs du Tour',sum(bool(x['tdf']) for x in CY.values()))
def cy(t,pred,d): cons(t,'cycliste',pred,d)
cy('Un vainqueur du Tour de France',lambda x:x['tdf'],1)
cy('Un Français vainqueur du Tour de France',lambda x:x['tdf'] and x['fr'],2)
cy('Un Belge vainqueur du Tour de France',lambda x:x['tdf'] and x['be'],3)
cy('Un vainqueur du Tour de France depuis 1980',lambda x:any(a>=1980 for a in x['tdf']),2)
cy('Un coureur cycliste français',lambda x:x['fr'],1)
# ================= STADES
ST={}
for r in loadr('stades.json')+loadr('stades_fr2.json')+[r for r in loadr('stades_fr.json') if (r.get('fr') or '').lower().startswith('stade')]+[dict(r,p=r['x'],z=r.get('z','FR'),extra=1) for r in loadr('extra_stades.json')+loadr('extra_stades_mc.json')]:
    n=lab(r)
    if not n or re.fullmatch(r'Q\d+',n): continue
    e=ST.get(r['p'])
    if not e: e=ST[r['p']]=dict(n=cap(n),s=int(r['s']),z=set(),cap=0,en=r.get('en',''))
    if r.get('z'): e['z'].add(r['z'])
    else: e['z'].add('FR')
    if r.get('cap'): e['cap']=max(e['cap'],int(float(r['cap'])))
ALS_={'Stade de la ville de Manchester':['Etihad','Etihad Stadium'],'Stadio Giuseppe Meazza':['San Siro','Giuseppe Meazza'],'Juventus Stadium':['Allianz Stadium'],'City of Manchester Stadium':['Etihad Stadium','Etihad'],'Stade Diego-Armando-Maradona':['San Paolo'],'Stade San Siro':['San Siro'],'Stade Metropolitano':['Wanda Metropolitano','Metropolitano'],'Stade Vélodrome':['Vélodrome','Orange Vélodrome'],'Stade de France':['SDF'],'Parc des Princes':['Le Parc'],'Stade Bollaert-Delelis':['Bollaert'],'Stade Geoffroy-Guichard':['Geoffroy-Guichard','Le Chaudron'],'Santiago Bernabéu':['Bernabéu'],'Stade Santiago-Bernabéu':['Bernabéu'],'Parc Olympique lyonnais':['Groupama Stadium'],'Roazhon Park':['Stade de la route de Lorient'],'Stade Pierre-Mauroy':['Decathlon Arena'],'Allianz Riviera':['Stade de Nice'],'Stade de la Beaujoire':['La Beaujoire'],'Stadio Giuseppe-Meazza':['San Siro'],'Stade Giuseppe-Meazza':['San Siro'],'Stade Maracanã':['Maracana']}
for q,e in ST.items():
    n=e['n']
    al=[e['en']] if e['en'] and latin(e['en']) and norm(e['en'])!=norm(n) and 'FR' not in e['z'] and e['s']>=30 else []
    for k,v in ALS_.items():
        if norm(k)==norm(n): al+=v
    if e['s']<25 and 'FR' not in e['z']: continue
    if re.search(r'Colisée|Circus|[Cc]irque|[Cc]ircuit|station',n): continue
    add('stade',n,e['s'],al,z=e['z'],capa=e['cap'],q=q)
print('stades',sum(x['c']=='stade' for x in D))
def sta(t,pred,d): cons(t,'stade',pred,d)
sta('Un stade ou une enceinte sportive en France',lambda x:'FR' in x['z'],1)
for z,txt,d in [('GB','au Royaume-Uni',2),('ES','en Espagne',2),('IT','en Italie',2),('DE','en Allemagne',2),('US','aux États-Unis',2),('BR','au Brésil',3)]:
    sta(f'Un stade {txt}',lambda x,z=z:z in x['z'],d)
sta('Un stade d’au moins 60 000 places',lambda x:x['capa']>=60000,3)
