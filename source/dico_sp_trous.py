# Trous de Wikidata (P54) constatés pour des joueurs connus : faits sûrs, ajoutés à la main.
# nom|clubs (clés des questions)|sélections ; le joueur est créé s'il manque (fiche : f_trous.json)
TROUS='''Houssem Aouar|ol,rom
Edon Zhegrova|lil
Wesley Saïd|ren,len,tfc
Martin Terrier|lil,ol,str,ren
Gaëtan Laborde|bor,mtp,ren,nic
Emanuel Emegha|str
Jérémy Le Douaron|bre
Steve Mounié|mtp,bre
Rayan Aït-Nouri|wol,mc,ang|DZ
Ousmane Dembélé|ren,dor,barca,psg
Kylian Mbappé|mon,psg,real
Bradley Barcola|ol,psg
Désiré Doué|ren,psg
Warren Zaïre-Emery|psg
João Neves|ben,psg
Vitinha|por,psg
Khvicha Kvaratskhelia|nap,psg
Gonçalo Ramos|ben,psg
Lucas Chevalier|lil,psg
Gianluigi Donnarumma|mil,psg,mc
Achraf Hakimi|real,dor,int,psg|MA
Marquinhos|rom,psg
Willian Pacho|psg
Fabián Ruiz|nap,psg
Randal Kolo Muani|nan,psg,juv,tot
Manuel Ugarte|psg,mu
Xavi Simons|psg,tot
Hugo Ekitike|rei,psg,liv
Mason Greenwood|mu,om
Pierre-Emerick Aubameyang|mil,mon,lil,ase,dor,ars,barca,che,om
Adrien Rabiot|psg,juv,om,mil,tfc
Pierre-Emile Højbjerg|bay,tot,om
Amine Gouiri|ol,nic,ren,om
Igor Paixão|om
Timothy Weah|psg,lil,juv,om
Rayan Cherki|ol,mc
Alexandre Lacazette|ol,ars
Corentin Tolisso|ol,bay
Malick Fofana|ol
Ainsley Maitland-Niles|ars,rom,ol
Florian Thauvin|om,new,len,bas
Elye Wahi|mtp,len,om
Odsonne Édouard|psg,tfc,len
Florian Sotoca|len
Loïs Openda|len,juv
Seko Fofana|mc,bas,len,ren
Kevin Danso|len,tot
Abdukodir Khusanov|len,mc
Jonathan David|lil,juv
Leny Yoro|lil,mu
Benjamin André|ren,lil
Olivier Giroud|mtp,ars,che,mil,lil
Jérémy Doku|ren,mc
Eduardo Camavinga|ren,real
Lesley Ugochukwu|ren,che
Arnaud Kalimuendo|psg,len,ren,nfo
Terem Moffi|lor,nic
Jean-Clair Todibo|tfc,barca,nic,wha
Khéphren Thuram|mon,nic,juv
Thijs Dallinga|tfc
Zakaria Aboukhlal|tfc
Akor Adams|mtp,sev
Teji Savanier|mtp
Joaquín Panichelli|str
Dilane Bakwa|bor,str,nfo
Mamadou Sarr|ol,str,che
Lassine Sinayoko|aux
Gaëtan Perrin|aux
Gauthier Hein|met,aux
Georges Mikautadze|met,aja,ol
Pierre Lees-Melou|nic,bre
Romain Del Castillo|ol,bre
Ludovic Ajorque|str,bre
Mahdi Camara|ase,bre
Junya Ito|rei
Amir Richardson|hac,rei
Yehvann Diouf|tro,rei,nic
Riyad Mahrez|hac,mc|DZ
Enzo Le Fée|lor,ren,rom
Matteo Guendouzi|lor,ars,om,laz
Andy Delort|mtp,tfc,nic,nan,met
Wissam Ben Yedder|tfc,sev,mon
Dimitri Payet|nan,ase,lil,om,wha
André-Pierre Gignac|lor,tfc,om
Nicolas Pépé|ang,lil,ars,nic
Christophe Galtier|om,lil,tfc,ang
Salif Keïta|ase,om,val
Japhet N’Doram|nan,mon
Ivan Ćurković|ase
Osvaldo Piazza|ase
Roger Magnusson|om,juv
Raymond Kopa|ang,rei,real
Just Fontaine|nic,rei
Michel Platini|ase,juv,acn
Laurent Blanc|mtp,nap,ase,aux,barca,om,int,mu
Zinédine Zidane|bor,juv,real
Éric Cantona|aux,om,bor,mtp,mu
David Trezeguet|mon,juv
Emmanuel Petit|mon,ars,barca,che
Thierry Henry|mon,juv,ars,barca
Didier Deschamps|nan,om,bor,juv,che,val
Robert Pirès|met,om,ars,avl
Fabrice Santos|soc'''
def _k(s): return ' '.join(re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s.lower().replace('’',' ')).encode('ascii','ignore').decode()).split())
_ix={}
for x in sorted([x for x in D if x['c']=='footballeur'],key=lambda x:x['p']):
    for a in [x['n']]+x['al']: _ix[_k(a)]=x
_rows=[l.split('|') for l in TROUS.split('\n') if not l.startswith('Fabrice Santos')]
_miss=[r[0] for r in _rows if _k(r[0]) not in _ix]
if _miss:
    _LB='OPTIONAL{?p rdfs:label ?fr FILTER(lang(?fr)="fr")}'
    _f=sparql('SELECT ?n ?p ?s ?y WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?p. ?p wikibase:sitelinks ?s. OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} }'%' '.join(json.dumps(n.replace('’',"'"),ensure_ascii=False)+'@en' for n in _miss),'f_trous')
    _f={_k(r['n']):r for r in _f}
    for n in _miss:
        r=_f.get(_k(n),{})
        _ix[_k(n)]=add('footballeur',n,int(r.get('s',20)),[],q=r.get('p','trou'+_k(n)),y=int(r.get('y',0)),cl=set(),zs=set(),z='',fr=False,gk=False)
    print('joueurs ajoutés à la main',_miss)
for r in _rows:
    x=_ix[_k(r[0])]
    x['cl']=x['cl']|set(r[1].split(','))
    if len(r)>2: x['zs']=x['zs']|set(r[2].split(','))
# noms d'usage en France à la place de l'état civil
for old,new in [('Jorge Luiz Frello','Jorginho'),('Alejandro Darío Gómez','Papu Gómez'),('Javier Hernández Balcázar','Chicharito'),('Frederico Rodrigues Santos','Fred'),('Francisco Román Alarcón','Isco'),('Fábio Henrique Tavares','Fabinho'),('Vitorino Hilton','Hilton'),('Marcos Ceará','Ceará'),('Sherrer Maxwell','Maxwell'),('Luis Nenê','Nenê'),('Everson Pereira da Silva','Everson'),('Maicon Douglas','Maicon'),('Cristiano Marques Gomes','Cris')]:
    for x in D:
        if x['c']=='footballeur' and x['n']==old:
            x['n']=new;x['al']=[old]+x['al']
            if new=='Jorginho': x['p']=58
