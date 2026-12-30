import json,re,os,subprocess,time,collections
D='/tmp/w/src/foot/';UA='planete-huit-build/1.0'
# titre en.wikipedia ; nom (si différent) ; pays ; poste G/D/M/A ; connu
P="""Pelé;;BR;A;1
Diego Maradona;;AR;A;1
Johan Cruyff;;NL;A;1
Michel Platini;;FR;M;1
Franz Beckenbauer;;DE;D;1
Ferenc Puskás;;HU;A;0
Eusébio;;PT;A;0
Alfredo Di Stéfano;;AR;A;0
Zinedine Zidane;;FR;M;1
Ronaldo (Brazilian footballer);Ronaldo;BR;A;1
Ronaldinho;;BR;M;1
Thierry Henry;;FR;A;1
George Best;;GB;A;0
Bobby Charlton;;GB;M;0
Bobby Moore;;GB;D;0
Lev Yashin;Lev Yachine;RU;G;0
Gerd Müller;;DE;A;0
Raymond Kopa;;FR;M;0
Just Fontaine;;FR;A;0
Garrincha;;BR;A;0
Zico (footballer);Zico;BR;M;0
Sócrates;;BR;M;0
Marco van Basten;;NL;A;1
Ruud Gullit;;NL;M;0
Frank Rijkaard;;NL;M;0
Karl-Heinz Rummenigge;;DE;A;0
Lothar Matthäus;;DE;M;0
Franco Baresi;;IT;D;0
Paolo Maldini;;IT;D;1
Dino Zoff;;IT;G;0
Roberto Baggio;;IT;A;1
Romário;;BR;A;0
Rivaldo;;BR;M;0
Roberto Carlos;;BR;D;0
Cafu;;BR;D;0
George Weah;;LR;A;0
Hristo Stoichkov;;BG;A;0
Gheorghe Hagi;;RO;M;0
Michael Laudrup;;DK;M;0
Peter Schmeichel;;DK;G;0
Eric Cantona;;FR;A;1
Jean-Pierre Papin;;FR;A;1
Alain Giresse;;FR;M;0
Jean Tigana;;FR;M;0
Didier Deschamps;;FR;M;1
Laurent Blanc;;FR;D;1
Marcel Desailly;;FR;D;0
Lilian Thuram;;FR;D;1
Bixente Lizarazu;;FR;D;0
Fabien Barthez;;FR;G;1
Patrick Vieira;;FR;M;1
Robert Pires;Robert Pirès;FR;M;0
David Trezeguet;David Trezeguet;FR;A;1
Youri Djorkaeff;;FR;M;0
Claude Makélélé;Claude Makelele;FR;M;0
Franck Ribéry;;FR;M;1
Nicolas Anelka;;FR;A;0
David Beckham;;GB;M;1
Paul Scholes;;GB;M;0
Steven Gerrard;;GB;M;0
Frank Lampard;;GB;M;0
Wayne Rooney;;GB;A;1
Alan Shearer;;GB;A;0
Ryan Giggs;;GB;M;0
Kaká;;BR;M;1
Andriy Shevchenko;Andriy Chevtchenko;UA;A;0
Luís Figo;;PT;M;1
Raúl (footballer);Raúl;ES;A;0
Francesco Totti;;IT;A;0
Alessandro Del Piero;;IT;A;0
Andrea Pirlo;;IT;M;0
Gianluigi Buffon;;IT;G;1
Fabio Cannavaro;;IT;D;0
Alessandro Nesta;;IT;D;0
Oliver Kahn;;DE;G;0
Miroslav Klose;;DE;A;0
Iker Casillas;;ES;G;1
Carles Puyol;;ES;D;0
Xavi (footballer, born 1980);Xavi;ES;M;0
Andrés Iniesta;;ES;M;1
Fernando Torres;;ES;A;0
David Villa;;ES;A;0
Samuel Eto'o;Samuel Eto’o;CM;A;0
Didier Drogba;;CI;A;1
Zlatan Ibrahimović;;SE;A;1
Pavel Nedvěd;;CZ;M;0
Dennis Bergkamp;;NL;A;0
Arjen Robben;;NL;M;0
Clarence Seedorf;;NL;M;0
Javier Zanetti;;AR;D;0
Lionel Messi;;AR;A;1
Cristiano Ronaldo;;PT;A;1
Neymar;;BR;A;1
Kylian Mbappé;;FR;A;1
Erling Haaland;;NO;A;1
Jude Bellingham;;GB;M;1
Lamine Yamal;;ES;A;1
Luka Modrić;;HR;M;1
Antoine Griezmann;;FR;A;1
Karim Benzema;;FR;A;1
Olivier Giroud;;FR;A;1
Ousmane Dembélé;;FR;A;1
N'Golo Kanté;N’Golo Kanté;FR;M;1
Paul Pogba;;FR;M;1
Hugo Lloris;;FR;G;1
Mike Maignan;;FR;G;0
Raphaël Varane;;FR;D;1
William Saliba;;FR;D;0
Theo Hernandez;Théo Hernandez;FR;D;0
Jules Koundé;;FR;D;0
Aurélien Tchouaméni;;FR;M;0
Eduardo Camavinga;;FR;M;0
Michael Olise;;FR;A;0
Désiré Doué;;FR;A;0
Bradley Barcola;;FR;A;0
Warren Zaïre-Emery;;FR;M;0
Marcus Thuram;;FR;A;0
Robert Lewandowski;;PL;A;1
Harry Kane;;GB;A;1
Mohamed Salah;;EG;A;1
Sadio Mané;;SN;A;0
Kevin De Bruyne;;BE;M;1
Eden Hazard;;BE;M;1
Romelu Lukaku;;BE;A;0
Thibaut Courtois;;BE;G;0
Manuel Neuer;;DE;G;1
Toni Kroos;;DE;M;0
Thomas Müller;;DE;A;0
Sergio Ramos;;ES;D;1
Gerard Piqué;;ES;D;0
Sergio Busquets;;ES;M;0
Rodri (footballer, born 1996);Rodri;ES;M;0
Pedri;;ES;M;0
Virgil van Dijk;;NL;D;1
Vinícius Júnior;Vinícius Júnior;BR;A;1
Rodrygo;;BR;A;0
Alisson Becker;Alisson;BR;G;0
Thiago Silva;;BR;D;0
Marcelo (footballer, born 1988);Marcelo;BR;D;0
Luis Suárez (footballer, born 1987);Luis Suárez;UY;A;1
Edinson Cavani;;UY;A;0
Ángel Di María;;AR;M;0
Sergio Agüero;;AR;A;0
Emiliano Martínez;;AR;G;0
Julián Alvarez;Julián Álvarez;AR;A;0
Lautaro Martínez;;AR;A;0
Achraf Hakimi;;MA;D;1
Gianluigi Donnarumma;;IT;G;0
Victor Osimhen;;NG;A;0
Son Heung-min;;KR;A;0
Khvicha Kvaratskhelia;;GE;A;0
Vitinha (footballer, born February 2000);Vitinha;PT;M;0
Jamal Musiala;;DE;M;0
Florian Wirtz;;DE;M;0
Bukayo Saka;;GB;A;0
Phil Foden;;GB;M;0
Cole Palmer;;GB;M;0
Riyad Mahrez;;DZ;A;0
Gareth Bale;;GB;A;1"""
P=[l.split(';') for l in P.split('\n')]

def get(url,data=None):
    for i in range(6):
        time.sleep(3 if i==0 else 20*i)
        a=['curl','-sS','-m','90','-A',UA,url]
        for d in data or []: a+=['--data-urlencode',d]
        r=subprocess.run(a,capture_output=True,text=True)
        try: return json.loads(r.stdout)
        except Exception: print('retry',r.stdout[-300:],r.stderr)
    raise SystemExit('échec réseau')

def pages(titles,cache):
    f=D+cache; C=json.load(open(f)) if os.path.exists(f) else {}
    miss=[t for t in titles if t not in C]
    for i in range(0,len(miss),40):
        b=miss[i:i+40]; cont={}; red={}; got={}
        while True:
            j=get('https://en.wikipedia.org/w/api.php',['action=query','prop=revisions|pageprops','ppprop=wikibase_item','rvprop=content','rvslots=main','redirects=1','format=json','formatversion=2','titles='+'|'.join(b)]+[f'{k}={v}' for k,v in cont.items()])
            q=j['query']
            for m in q.get('normalized',[])+q.get('redirects',[]): red[m['from']]=m['to']
            for p in q['pages']:
                g=got.setdefault(p['title'],{})
                if 'revisions' in p: g['w']=p['revisions'][0]['slots']['main']['content']
                if 'pageprops' in p: g['q']=p['pageprops']['wikibase_item']
            if 'continue' not in j: break
            cont=j['continue']
        for t in b:
            u=t
            while u in red: u=red[u]
            C[t]=got[u]
        json.dump(C,open(f,'w'),ensure_ascii=False)
    return C
W=pages([p[0] for p in P],'wiki.json')
BD=pages(["Ballon d'Or",'List of UEFA Champions League top scorers'],'lists.json')
for t,v in W.items():
    if 'w' not in v or '{{Infobox football biography' not in v['w']: print('PROBLEME',t,v.get('w','')[:200])

def clean(s):
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    s=re.sub(r'<ref[^>]*/>','',s); s=re.sub(r'<ref[^>]*>.*?</ref>','',s,flags=re.S)
    for _ in range(4): s=re.sub(r'\{\{\s*(?:efn[\w-]*|refn|sfn|#tag:ref|cite[^{}|]*)\b(?:[^{}]|\{\{[^{}]*\}\})*\}\}','',s,flags=re.I)
    return s
def links(s): return re.sub(r'\[\[(?:[^\]|]*\|)?([^\]|]*)\]\]',r'\1',s)
def infobox(w):
    i=w.find('{{Infobox football biography'); d=0; j=i; cur=''; parts=[]
    while j<len(w):
        two=w[j:j+2]
        if two in ('{{','[['): d+=1; cur+=two; j+=2; continue
        if two in ('}}',']]'):
            d-=1; cur+=two; j+=2
            if d==0: break
            continue
        if w[j]=='|' and d==1: parts.append(cur); cur=''
        else: cur+=w[j]
        j+=1
    parts.append(cur[:-2])
    return {k.strip():v.strip() for k,_,v in (p.partition('=') for p in parts[1:])}
def num(s):
    s=links(s or '').replace(',','').strip()
    m=re.fullmatch(r'\(?(\d+)\)?\s*(\+)?',s)
    return int(m[1]) if m and not m[2] else None

def senior(ib):
    R=[];i=1
    while f'clubs{i}' in ib or f'years{i}' in ib:
        c=ib.get(f'clubs{i}','')
        if c: R.append((ib.get(f'years{i}',''),c,num(ib.get(f'caps{i}')),num(ib.get(f'goals{i}'))))
        i+=1
    return R
def clubname(c):
    loan='loan' in c.lower()
    c=c.replace('→','')
    m=re.search(r'\[\[([^\]|]+)',c)
    s=m[1] if m else re.sub(r'\(.*?\)|\{\{.*?\}\}','',c)
    return s.strip(),loan
NOTSEN=re.compile(r'School|under|U-?\d\d|Olymp|\bB\b|youth|amateur|schoolboy|autonomous|Catalonia|Basque|Galicia|Andalusia|Castile|XI\b|futsal|beach| A2|military|League',re.I)
def national(ib):
    R=[]
    for i in range(1,16):
        t=ib.get(f'nationalteam{i}',ib.get(f'national_team{i}',''))
        t2=links(t)
        if t2 and t2 not in('Kuwait','Colombia') and not NOTSEN.search(t2) and not NOTSEN.search(t.split('|')[0]):
            R.append((t2,num(ib.get(f'nationalcaps{i}',ib.get(f'national_caps{i}'))),num(ib.get(f'nationalgoals{i}',ib.get(f'national_goals{i}')))))
    return R

OUI=re.compile(r'Cup|Liga|League|Lig\b|Bundesliga|Serie A|Série A|Ligue|Division|Eredivisie|Shield|Champions|Libertadores|Copa|Coupe|Coppa|Pokal|Olympic|Championship|Campeonato|Finalissima|Trophée|Supercopp?a|Taça|Primera|Primeira|Games|Liha|HNL|Premiership|Recopa|Torneio|Soccer Bowl|A Group|Bajnokság|Ekstraklasa')
NON=re.compile(r'Dream|\bXI\b|Team|Squad|Midfielder|MVP|Goalkeeper|Silver|Bronze|second|2nd|Second|Most|Ballon|Footballer|Hall|[Gg]oal|hat-trick|Golden|Serie B|Segunda|Division [23]|Eerste|Tercera|Regionalliga|Verbands|Oberliga|B Nacional|Youth|Primavera|Juvenil|Viareggio|Toulon|Atlantic Conference|Eastern|Western|Central Division')
def honours(w):
    m=re.search(r'\n(={2,3})\s*(?:Career )?(?:Honou?rs|Achievements)[^=\n]*\1',w)
    if not m: return None
    rest=w[m.end():]
    e=re.search(r'\n={2,%d}[^=]'%len(m[1]),rest)
    s=clean(rest[:e.start()] if e else rest)
    out=[];skip=False;skiplvl=0
    for line in s.split('\n'):
        l=line.strip()
        h=re.match(r"(=+)\s*(.*?)\s*=+$",l) or re.match(r"^(;|''')\s*(.*?)(?:''')?(?:\{\{.*)?$",l)
        if h:
            t=links(h[2])
            bad=bool(re.search(r'Individual|Manage|Coach|Order|Record|Decoration|Award|Youth|Other|Special|Personal|Executive|Beach|Futsal',t,re.I))
            if h[1].startswith('='): skip=bad; skiplvl=len(h[1]) if bad else 0
            elif not skiplvl: skip=bad
            elif not bad and re.search('Player',t): skip=False;skiplvl=0
            continue
        if skip or not l.startswith('*'): continue
        l=links(l.lstrip('* '))
        l=re.sub(r"\{\{[^{}]*\}\}|'''?|<[^>]+>",'',l)
        l=re.split(r'(?i)runners?[- ]up|third[- ]place|fourth[- ]place|finalist|;',l)[0]
        if ':' not in l: continue
        comp,val=l.split(':',1)
        comp=re.sub(r'\(\d+\)','',comp).strip()
        if not OUI.search(comp) or NON.search(comp): continue
        if re.search(r'(?i)under|U-?\d\d|youth|junior|top scorer|player|team of|award|runner|third|medal of|order',comp): continue
        n=len(re.findall(r'(?<![\d–-])(?:19|20)\d\d(?:[–/-]\d{2,4})?(?![\d])',val))
        if n: out.append((comp,n))
    return out

LIGUES={'La Liga','Premier League','Serie A','Bundesliga','Ligue 1','Division 1','French Division 1','Eredivisie','Primeira Liga','Primera División','Argentine Primera División','Uruguayan Primera División','Campeonato Brasileiro Série A','Brazilian Série A','MLS Cup','Football League First Division','Saudi Pro League','Süper Lig','1.Lig','Soviet Top League','Vyshcha Liha','Nemzeti Bajnokság I','Austrian Bundesliga','Belgian Pro League','Qatar Stars League','Scottish Premiership','Swiss Super League','Czech Republic Football League','Czechoslovak First League','Ekstraklasa','Divizia A','A Group','Prva HNL','Alpha Ethniki/Super League Greece','Danish 1st Division/Danish Superliga','Liberian Premier League','North American Soccer League','North American Soccer League, Soccer Bowl','NASL','J1 League','Uzbek League','Campeonato Profesional'}
C1=re.compile(r'^(UEFA Champions League|European Cup)(\s*/\s*(UEFA )?(Champions League|European Cup))?$')
# Ballon d’Or : tableau « Wins by player »
s=BD["Ballon d'Or"]['w']; s=s[s.index('=== Wins by player ==='):s.index('=== Wins by country ===')]
BDO={}
for row in s.split('\n|-')[1:]:
    m=re.search(r'\[\[([^\]|]+)',row)
    cells=[l for l in clean(row).split('\n') if l.startswith('|') and not l.startswith('|}')]
    if not m or len(cells)<3: continue
    BDO[m[1]]=[int(x[0]) if (x:=re.findall(r'^\|\s*(\d+)',c)) else 0 for c in cells[:3]]
assert BDO['Lionel Messi'][0]==8 and BDO['Cristiano Ronaldo'][0]==5, BDO
# Wikidata : célébrité, naissance, taille
ids={p[0]:W[p[0]]['q'] for p in P}
f=D+'wikidata.json'
if os.path.exists(f): WD=json.load(open(f))
else:
    sp='SELECT ?p ?sl ?b ?h WHERE { VALUES ?p {%s} ?p wikibase:sitelinks ?sl. OPTIONAL{?p wdt:P569 ?b} OPTIONAL{?p p:P2048/psn:P2048/wikibase:quantityAmount ?h} }'%' '.join('wd:'+q for q in ids.values())
    time.sleep(1)
    r=subprocess.run(['curl','-sS','-m','90','-A',UA,'-H','Accept: application/sparql-results+json','https://query.wikidata.org/sparql','--data-urlencode','query='+sp],capture_output=True,text=True)
    WD=json.loads(r.stdout); json.dump(WD,open(f,'w'))
wd={}
for x in WD['results']['bindings']:
    g=wd.setdefault(x['p']['value'].split('/')[-1],{'h':[]}); g['sl']=int(x['sl']['value'])
    if 'b' in x: g['b']=int(x['b']['value'][:4])
    if 'h' in x: g['h'].append(float(x['h']['value']))

def height(s):
    s=s or ''
    m=re.search(r'(?<![\d.])([12][.,]\d\d?)\s*\|?\s*m\b',s) or re.search(r'\bm\s*=\s*([12]\.\d\d?)',s) or re.search(r'convert\|([12]\.\d\d?)\|m',s)
    if m: return round(float(m[1].replace(',','.'))*100)
    m=re.search(r'\b(1[5-9]\d|20\d)\s*\|?\s*cm',s)
    if m: return int(m[1])
    m=re.search(r'ft\s*=\s*(\d)\s*\|\s*in\s*=\s*([\d.]+)',s) or re.search(r'height\|(\d)\|([\d.]+)',s) or re.search(r'(\d)\s*ft\s*([\d.]+)',s)
    return round((int(m[1])*12+float(m[2]))*2.54) if m else None

POS={'G':'Gardien','D':'Défenseur','M':'Milieu','A':'Attaquant'}
RES=re.compile(r' (B|C|II)$| (B|C|II) |Atlètic|Castilla|Castile|[Rr]eserve|Jong ')
items=[];probs=[]
for t,nom,z,pos,k in P:
    w=W[t]['w'];ib=infobox(clean(w));q=W[t]['q'];d=wd[q];v={}
    nom=nom or re.sub(r' \(.*\)','',t)
    sr=senior(ib);nat=national(ib)
    actif=int(bool(re.search(r'[–-]\s*(present)?\s*$',clean(ib.get('years%d'%max([int(x[5:]) for x in ib if re.fullmatch(r'years\d+',x) and ib[x]]),'')))))
    if nat and all(c is not None for _,c,_ in nat):
        v['sel']=sum(c for _,c,_ in nat)
        if all(g is not None for _,_,g in nat):
            v['selbuts']=sum(g for _,_,g in nat)
            if v['sel']>=10: v['selratio']=round(v['selbuts']/v['sel'],3)
    if sr and all(c is not None and g is not None for _,_,c,g in sr):
        v['matchs']=sum(r[2] for r in sr);v['buts']=sum(r[3] for r in sr)
        v['ratio']=round(v['buts']/v['matchs'],3)
        cm=collections.Counter();cg=collections.Counter()
        for _,c,m,g in sr:
            n,_l=clubname(c);cm[n]+=m;cg[n]+=g
        v['clubmax']=max(cm.values());v['butsclub']=max(cg.values())
    else: probs.append((nom,'carrière incomplète'))
    cl={clubname(c)[0] for _,c,_,_ in sr if not RES.search(clubname(c)[0])}
    if cl: v['clubs']=len(cl)
    ys=set()  # saisons couvertes, sans compter les années d’interruption
    for r in sr:
        y=clean(r[0]); m=[int(x) for x in re.findall(r'(?:19|20)\d\d',y)]
        if not m: continue
        fin=m[-1] if len(m)>1 else (2026 if re.search(r'[–-]\s*(present)?\s*$',y) else m[0])
        ys.update(range(m[0],fin))
    if ys: v['duree']=len(ys)
    cats=re.findall(r'\[\[Category:([^\]|]+)',w)
    wc={c[:4] for c in cats if re.fullmatch(r'(19|20)\d\d FIFA World Cup players',c)}
    cont={c for c in cats if re.fullmatch(r'UEFA Euro (19|20)\d\d players|(19|20)\d\d (Copa América|Africa Cup of Nations|AFC Asian Cup|CONCACAF Gold Cup) players|Copa América (19|20)\d\d players',c)}
    v['cdm']=len(wc);v['phases']=len(wc)+len(cont)
    h=honours(w)
    if h:
        v['trophees']=sum(n for _,n in h)
        v['champ']=sum(n for c,n in h if c in LIGUES)
        v['c1']=sum(n for c,n in h if C1.match(c))
    else: probs.append((nom,'pas de palmarès'))
    b=BDO.get(t,[0,0,0]);v['bdo']=b[0];v['podiums']=sum(b)
    hb=height(ib.get('height'))
    hw=[round(x*100) for x in d['h'] if 1.4<x<2.2]
    if hb: v['taille']=hb
    elif len(set(hw))==1: v['taille']=hw[0]
    if hb and hw and min(abs(hb-x) for x in hw)>4: probs.append((nom,'taille infobox/wikidata',hb,hw))
    m=re.search(r'\|\s*((?:19|20)\d\d)\s*\|',ib.get('birth_date',''))
    an=int(m[1]) if m else d['b']
    if 'b' in d and d['b']!=an: probs.append((nom,'naissance',an,d['b']))
    v['ancien']=an;v['jeune']=an;v['celebrite']=d['sl']
    items.append({'q':q,'nom':nom,'z':z,'an':an,'actif':actif,'k':int(k),'info':POS[pos],'v':v})

def C(id,e,n,t,g,u,x,asc=0,f='',z=0,src='https://en.wikipedia.org/',s='Wikipédia',note=''):
    return dict(id=id,e=e,n=n,t=t,g=g,u=u,x=x,s=s,y='décembre 2026',src=src,asc=asc,f=f,z=z,note=note)
bd='https://en.wikipedia.org/wiki/Ballon_d%27Or'
cats=[
C('sel','🏳️','Sélections','Matchs en équipe nationale A','Sélection','sélections','Le nombre de matchs joués avec l’équipe nationale A. Les équipes de jeunes ne comptent pas. Cristiano Ronaldo est numéro 1.',f='sel'),
C('selbuts','🎯','Buts en sélection','Buts avec l’équipe nationale A','Sélection','buts','Le nombre de buts marqués avec l’équipe nationale A. Les équipes de jeunes ne comptent pas. Cristiano Ronaldo est numéro 1.',f='sel'),
C('selratio','📈','Buts par sélection','Moyenne de buts par match','Sélection','buts par match','La moyenne de buts par match en équipe nationale (au moins 10 sélections). Un joueur qui marque une fois tous les deux matchs a 0,5.',f='sel'),
C('matchs','👟','Matchs en championnat','Toute la carrière en club','Club','matchs','Les matchs de championnat joués en club pendant toute la carrière. Les coupes, la Ligue des champions et la sélection ne comptent pas.',f='matchs'),
C('buts','⚽','Buts en championnat','Toute la carrière en club','Club','buts','Les buts marqués en championnat avec tous ses clubs. Les coupes et la sélection ne comptent pas ; pour les anciens Brésiliens, les championnats d’État sont inclus.',f='buts'),
C('ratio','🔥','Buts par match en club','Moyenne en championnat','Club','buts par match','La moyenne de buts par match de championnat sur toute la carrière. Les autres compétitions ne comptent pas.',f='buts'),
C('clubmax','🏠','Fidélité à un club','Matchs de championnat','Club','matchs','Le plus grand nombre de matchs de championnat joués sous un même maillot. Les coupes ne comptent pas.',f='matchs'),
C('butsclub','🥅','Buts pour un même club','Buts de championnat','Club','buts','Le plus grand nombre de buts de championnat marqués pour un seul et même club. Les coupes ne comptent pas.',f='buts'),
C('clubs','🧳','Globe-trotteur','Nombre de clubs','Club','clubs','Le nombre de clubs différents en carrière professionnelle, prêts compris. Les équipes réserves ne comptent pas.',f='clubs'),
C('duree','⏳','Longévité','Années jouées en club','Club','ans','Le nombre d’années passées en club chez les pros, sans compter les pauses. Pour les joueurs en activité, on s’arrête à 2026.',f='duree'),
C('cdm','🌍','Coupes du monde','Phases finales avec sa sélection','Compétitions','éditions','Le nombre de Coupes du monde où le joueur faisait partie du groupe, même sans jouer. Les qualifications ne comptent pas.',f='tournois',z=0),
C('phases','🎪','Grands tournois','Mondial + tournois continentaux','Compétitions','tournois','Le nombre de phases finales dans le groupe : Coupe du monde, Euro, Copa América, CAN, Coupe d’Asie. Les qualifications ne comptent pas.',f='tournois'),
C('trophees','🏆','Trophées collectifs','Titres gagnés en club et sélection','Palmarès','titres','Tous les titres d’équipe listés au palmarès : championnats, coupes, supercoupes, sélection. Les récompenses individuelles ne comptent pas.',f='titres'),
C('champ','🥇','Championnats gagnés','Titres de champion national','Palmarès','titres','Le nombre de titres de champion d’un pays (Ligue 1, Liga, Premier League…). Les championnats régionaux et de 2e division ne comptent pas.',f='titres'),
C('c1','⭐','Ligues des champions','C1 ou Coupe d’Europe des clubs','Palmarès','titres','Le nombre de Ligues des champions (ex-Coupe des clubs champions) gagnées. La Ligue Europa ne compte pas.',f='titres',z=1),
C('bdo','🟡','Ballons d’or','Nombre de trophées','Ballon d’or','Ballons d’or','Le nombre de Ballons d’or gagnés. Avant 1995, seuls les Européens pouvaient l’avoir : Pelé et Maradona en ont donc zéro. Messi est numéro 1.',f='bdo',z=1,src=bd),
C('podiums','🥉','Podiums au Ballon d’or','Places de 1er, 2e ou 3e','Ballon d’or','podiums','Le nombre de fois dans les trois premiers du Ballon d’or. Avant 1995, seuls les Européens pouvaient être classés. Messi est numéro 1.',f='bdo',z=1,src=bd),
C('taille','📏','Les plus grands','Taille du joueur','Profil','cm','La taille du joueur en centimètres, telle qu’indiquée sur sa fiche. Le plus grand est premier.',f='taille'),
C('ancien','🕰️','Les plus anciens','Année de naissance','Profil','(année)','L’année de naissance : plus le joueur est né tôt, mieux il est classé.',asc=1,f='age'),
C('jeune','🐣','Les plus jeunes','Année de naissance','Profil','(année)','L’année de naissance : plus le joueur est né tard, mieux il est classé.',f='age'),
C('celebrite','📣','Célébrité','Nombre de Wikipédias','Profil','langues','Le nombre de langues dans lesquelles le joueur a une page Wikipédia. Cela mesure sa renommée mondiale, pas son talent.',f='celebrite',s='Wikidata',src='https://www.wikidata.org/'),
]
pre=[{'id':i,'n':n,'e':e,'k':k} for i,n,e,k in [
('classique','Classique','🎯','sel buts c1 bdo trophees celebrite taille cdm'),
('buteurs','Les buteurs','⚽','selbuts selratio buts ratio butsclub bdo c1 jeune'),
('palmares','Le palmarès','🏆','trophees champ c1 bdo podiums cdm phases sel'),
('carriere','La carrière','🧳','matchs clubmax clubs duree sel cdm ancien celebrite')]]
for c in cats:
    if 'numéro 1' not in c['x']:
        vals=[i['v'][c['id']] for i in items if c['id'] in i['v']]; top=(min if c['asc'] else max)(vals)
        n=[i['nom'] for i in items if i['v'].get(c['id'])==top]
        c['x']+=' Ici, '+(' et '.join(n)+(' sont' if len(n)>1 else ' est')+' numéro 1.' if len(n)<4 else 'plusieurs joueurs sont à égalité en tête.')
json.dump({'items':items,'cats':cats,'pre':pre},open(D+'deck.json','w'),ensure_ascii=False,separators=(',',':'))

print(len(items),'joueurs ; connus',sum(i['k'] for i in items),'; actifs',sum(i['actif'] for i in items),'; qid uniques',len({i['q'] for i in items}))
for c in cats:
    r=sorted([(i['v'][c['id']],i['nom']) for i in items if c['id'] in i['v']],key=lambda x:x[0],reverse=not c['asc'])
    print(c['id'],len(r),'| top',r[:7],'| fin',r[-3:])
print(probs)
for n in ['Lionel Messi','Cristiano Ronaldo','Pelé','Diego Maradona','Zinedine Zidane','Michel Platini','Thierry Henry','Kylian Mbappé','Ronaldo','Johan Cruyff','Alfredo Di Stéfano','Paolo Maldini','Gianluigi Buffon','Didier Deschamps','Karim Benzema','Luka Modrić','Franz Beckenbauer','Just Fontaine']:
    x=next(i for i in items if i['nom']==n);print(n,x['actif'],x['v'])

# Recoupement avec deux listes Wikipédia indépendantes des infobox
L=pages(["List of men's footballers with 100 or more international caps","List of men's footballers with 50 or more international goals"],'lists2.json')
idx={W[p[0]]['q']:p[0] for p in P}
for title,v in L.items():
    key='sel' if 'caps' in title else 'selbuts'; R={}; cur=None
    for row in clean(v['w']).split('\n|-'):
        if key=='sel':
            nb=[int(x) for x in re.findall(r'(?m)^[!|](?:[^\n|]*\|)?\s*(\d{3})\s*$',row)]
            if nb: cur=nb[-1]
            for t in re.findall(r'\[\[([^\]|]+)',row): R.setdefault(t,cur)
        else:
            m=re.search(r'\{\{sort ?name\|([^|}]+)\|([^|}]+)',row) or re.search(r'\[\[([^\]|]+?)()(?:\||\]\])',row)
            g=re.search(r'(?:\|(\d+)\]\]|\n\|[^\n|]*?\b(\d{2,3}))\s*\|\|\s*\d+',row)
            if m and g: R[(m[1]+' '+m[2]).strip()]=int(g[1] or g[2])
    ok=0;ko=[]
    for it in items:
        t=re.sub(r' \(.*','',idx[it['q']]); r=R.get(idx[it['q']],R.get(t))
        if r is None or key not in it['v']: continue
        if r==it['v'][key]: ok+=1
        else: ko.append((it['nom'],it['v'][key],r))
    print('RECOUPEMENT',key,'concordants',ok,'écarts',ko)
