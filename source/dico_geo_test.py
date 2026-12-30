#!/usr/bin/env python3
"""Test de rappel : chaque nom doit être trouvé (comme l'appli) et accepté."""
import json,re,sys,unicodedata,random,collections
f=next((a for a in sys.argv[1:] if a[0]!='-'),'/tmp/w/src/fus/v2/raw/geo/geo.travail.json')
J=json.load(open(f));D=J['dict'];Q={z['t']:z for z in J['q']}
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')))
def cl(z): return {D[i]['c'] for i in z['a']}|{z['c']}
T={
"Une ville française (outre-mer compris)":"Paris|Marseille|Lyon|Toulouse|Nice|Nantes|Brest|Pau|Annecy|Chamonix|Saint-Tropez|Deauville|Vichy|Lourdes|Carcassonne|Bayeux|Sarlat|Menton|Roubaix|Saint-Denis|Fort-de-France|Cayenne|Nouméa|Papeete|Gap|Digne|Guéret|Mende|Foix|Privas|Cholet|Sète|Arles",
"Une ville d'Europe":"Rome|Londres|Berlin|Bruges|Venise|Porto|Séville|Cracovie|Gdansk|Split|Dubrovnik|Liverpool|Manchester|Turin|Vérone|Pise|Graz|Gand|Liège|Bâle|Salzbourg|Heidelberg|Tampere|Bergen|Aarhus|Plovdiv|Constanta|Brno|Kosice|Maastricht|Utrecht|Eindhoven",
"Une ville d'Asie":"Tokyo|Kyoto|Hiroshima|Nagasaki|Shanghai|Canton|Shenzhen|Chengdu|Bombay|Calcutta|Bangalore|Agra|Jaipur|Bénarès|Phuket|Chiang Mai|Samarcande|Ispahan|Chiraz|Alep|Bassora|Mossoul|Djeddah|Dubaï|Izmir|Antalya|Karachi|Lahore|Surabaya|Busan|Saïgon|Da Nang",
"Une ville d'Afrique":"Le Caire|Alexandrie|Louxor|Marrakech|Casablanca|Fès|Tanger|Agadir|Oran|Constantine|Sfax|Sousse|Lagos|Kano|Abidjan|Bouaké|Kumasi|Douala|Lubumbashi|Goma|Mombasa|Zanzibar|Durban|Le Cap|Johannesburg|Tombouctou|Bamako|Benghazi|Saint-Louis",
"Une ville d'Amérique":"New York|Chicago|Boston|Miami|Orlando|Las Vegas|Seattle|Denver|La Nouvelle-Orléans|Détroit|Montréal|Québec|Toronto|Vancouver|Guadalajara|Cancun|Acapulco|La Havane|Medellin|Cali|Cuzco|Valparaíso|Córdoba|Rosario|Manaus|Recife|Curitiba|Ushuaia|Guayaquil|Santiago",
"Une ville d'Océanie":"Sydney|Melbourne|Brisbane|Perth|Adélaïde|Canberra|Auckland|Wellington|Christchurch|Nouméa|Papeete|Suva|Darwin|Hobart",
"Une ville des États-Unis":"New York|Los Angeles|Houston|Phoenix|Philadelphie|Dallas|Austin|San Francisco|Portland|Nashville|Memphis|Atlanta|Baltimore|Buffalo|Cleveland|Pittsburgh|Cincinnati|Salt Lake City|Honolulu|Anchorage|Washington|Kansas City|Saint-Louis|Tampa",
"Une ville d'Espagne":"Madrid|Barcelone|Valence|Séville|Bilbao|Malaga|Grenade|Cordoue|Tolède|Saragosse|Salamanque|Alicante|Murcie|Benidorm|Marbella|Saint-Sébastien|Pampelune|Vigo|Cadix|Gijón",
"Une ville d'Italie":"Rome|Milan|Naples|Turin|Palerme|Gênes|Bologne|Florence|Venise|Vérone|Bari|Catane|Pise|Sienne|Parme|Modène|Trieste|Padoue|Côme|Assise",
"Une ville d'Allemagne":"Berlin|Hambourg|Munich|Cologne|Francfort|Stuttgart|Düsseldorf|Dortmund|Leipzig|Dresde|Brême|Hanovre|Nuremberg|Bonn|Mayence|Heidelberg|Fribourg|Aix-la-Chapelle",
"Une ville du Royaume-Uni":"Londres|Birmingham|Liverpool|Manchester|Leeds|Glasgow|Édimbourg|Cardiff|Belfast|Bristol|Oxford|Cambridge|York|Bath|Brighton|Newcastle|Sheffield|Nottingham",
"Une ville qui a un métro":"Paris|Lyon|Marseille|Lille|Toulouse|Rennes|Londres|New York|Moscou|Tokyo|Barcelone|Milan|Naples|Turin|Porto|Lausanne|Montréal|Santiago|Le Caire|Alger|Dubaï|Delhi|Bangkok|Shanghai|Séville|Bilbao",
"Une ville qui a accueilli des Jeux olympiques (été ou hiver, jusqu'en 2026)":"Paris|Londres|Athènes|Chamonix|Grenoble|Albertville|Turin|Sotchi|Lake Placid|Atlanta|Barcelone|Sydney|Pékin|Calgary|Nagano|Lillehammer|Innsbruck|Saint-Moritz|Anvers",
"Une préfecture de département français":"Bourg-en-Bresse|Laon|Moulins|Digne|Gap|Nice|Privas|Charleville-Mézières|Foix|Troyes|Rodez|Aurillac|Tulle|Guéret|Périgueux|Évreux|Chartres|Quimper|Auch|Mont-de-Marsan|Lons-le-Saunier|Saint-Lô|Vesoul|Mâcon|Melun|Niort|Bobigny|Créteil|Nanterre|Évry|Cergy",
"Un fleuve ou une rivière qui coule en France":"Seine|Loire|Rhône|Garonne|Rhin|Dordogne|Lot|Tarn|Marne|Oise|Saône|Isère|Durance|Allier|Cher|Vienne|Adour|Somme|Orne|Vilaine|Charente|Ardèche|Verdon|Gard|Hérault|Aude|Meuse|Moselle|Yonne|Aisne|Doubs|Mayenne",
"Un fleuve ou une rivière d'Europe":"Danube|Volga|Tamise|Pô|Tibre|Arno|Èbre|Tage|Douro|Guadalquivir|Elbe|Oder|Vistule|Dniepr|Don|Rhin|Meuse|Escaut|Shannon|Severn|Drave|Save|Tisza|Vltava|Neva|Daugava",
"Un fleuve ou une rivière d'Asie":"Gange|Indus|Mékong|Yangzi Jiang|Fleuve Jaune|Tigre|Euphrate|Jourdain|Amour|Ob|Léna|Ienisseï|Brahmapoutre|Irrawaddy|Amou-Daria|Syr-Daria|Chao Phraya|Yamuna|Irtych",
"Un fleuve ou une rivière d'Afrique":"Nil|Congo|Niger|Zambèze|Sénégal|Gambie|Orange|Limpopo|Okavango|Volta|Oubangui|Nil Bleu|Nil Blanc|Kasaï|Chari",
"Un fleuve ou une rivière d'Amérique du Nord":"Mississippi|Missouri|Colorado|Saint-Laurent|Yukon|Rio Grande|Hudson|Potomac|Ohio|Mackenzie|Columbia|Arkansas|Tennessee",
"Un fleuve ou une rivière d'Amérique du Sud":"Amazone|Orénoque|Paraná|Paraguay|São Francisco|Magdalena|Rio Negro|Madeira|Uruguay|Tapajós|Xingu",
"Un affluent de la Seine (direct ou indirect)":"Marne|Oise|Yonne|Aube|Aisne|Eure|Loing|Essonne",
"Un affluent du Rhône (direct ou indirect)":"Saône|Isère|Drôme|Durance|Ardèche|Ain|Doubs|Gard|Verdon",
"Un affluent de la Loire (direct ou indirect)":"Allier|Cher|Indre|Vienne|Maine|Sarthe|Mayenne|Loir|Creuse|Nièvre|Loiret",
"Un fleuve qui se jette dans la Méditerranée ou dans la mer du Nord":"Rhône|Nil|Pô|Èbre|Rhin|Elbe|Weser|Escaut|Tamise|Aude|Var|Hérault|Tibre",
"Un fleuve ou une rivière qui traverse une capitale":"Seine|Tamise|Tibre|Danube|Vistule|Moskova|Nil|Tigre|Potomac|Vltava|Tage|Dniepr|Manzanares|Liffey|Sprée",
"Un volcan":"Etna|Vésuve|Stromboli|Fuji|Krakatoa|Kilimandjaro|Pinatubo|Popocatepetl|Cotopaxi|Teide|Eyjafjallajökull|Montagne Pelée|Piton de la Fournaise|Soufrière|Santorin|Merapi|Vulcano|Puy de Dôme|Mauna Loa|Yellowstone",
"Un sommet des Alpes":"Mont Blanc|Cervin|Mont Rose|Eiger|Jungfrau|Grossglockner|Triglav|Zugspitze|Barre des Écrins|Grand Paradis|Mont Viso|Aiguille du Midi|Meije|Grandes Jorasses",
"Un sommet de plus de 8 000 mètres":"Everest|K2|Kangchenjunga|Lhotse|Makalu|Cho Oyu|Dhaulagiri|Manaslu|Nanga Parbat|Annapurna|Shishapangma|Gasherbrum I|Broad Peak",
"Une montagne ou un volcan situé (au moins en partie) en France, outre-mer compris":"Mont Blanc|Puy de Dôme|Ventoux|Piton de la Fournaise|Montagne Pelée|Soufrière|Vignemale|Piton des Neiges|Canigou|Pic du Midi|Puy de Sancy|Ballon d'Alsace|Mont Aigoual|Crêt de la Neige",
"Une montagne ou un volcan d'Europe":"Etna|Olympe|Ben Nevis|Elbrouz|Mont Athos|Aneto|Vésuve|Mulhacén|Hekla|Snowdon",
"Une île, un archipel ou un pays insulaire de la mer Méditerranée":"Corse|Sicile|Sardaigne|Crète|Chypre|Malte|Majorque|Ibiza|Rhodes|Corfou|Santorin|Mykonos|Capri|Elbe|Djerba|Porquerolles|Baléares|Cyclades|Stromboli|Lampedusa|Ischia|Lesbos",
"Une île, un archipel ou un pays insulaire de l'océan Atlantique (Caraïbes comprises ou non)":"Islande|Irlande|Açores|Madère|Canaries|Tenerife|Cap-Vert|Bermudes|Bahamas|Cuba|Sainte-Hélène|Terre-Neuve|Ré|Oléron|Noirmoutier|Ouessant|Belle-Île|Jersey|Malouines|Féroé|Martinique",
"Une île, un archipel ou un pays insulaire de l'océan Pacifique":"Tahiti|Galápagos|Bora-Bora|Hawaï|Fidji|Samoa|Galápagos|Île de Pâques|Japon|Nouvelle-Zélande|Nouvelle-Calédonie|Bornéo|Taïwan|Philippines|Guam|Marquises|Moorea|Okinawa|Vancouver",
"Une île, un archipel ou un pays insulaire de l'océan Indien":"Madagascar|La Réunion|Maurice|Seychelles|Maldives|Mayotte|Comores|Sri Lanka|Zanzibar|Bali|Java|Sumatra|Socotra|Rodrigues",
"Une île, un archipel ou un pays insulaire de la mer des Caraïbes":"Cuba|Jamaïque|Hispaniola|Porto Rico|Guadeloupe|Martinique|Barbade|Aruba|Curaçao|Saint-Barthélemy|Saint-Barth|Saint-Martin|Antigua|Marie-Galante|Les Saintes",
"Une île française":"Porquerolles|Batz|Bréhat|Corse|Ré|Oléron|Belle-Île|Noirmoutier|Ouessant|Groix|Yeu|Bréhat|Porquerolles|Tahiti|Réunion|Mayotte|Martinique|Guadeloupe",
"Une île grecque":"Crète|Rhodes|Corfou|Santorin|Mykonos|Lesbos|Paros|Naxos|Zante|Céphalonie|Kos|Samos|Ithaque|Délos",
"Une mer, un océan ou un golfe qui borde l'Europe":"Atlantique|Méditerranée|Noire|Baltique|Nord|Manche|Adriatique|Égée|Tyrrhénienne|Irlande|Norvège|Barents|Gascogne|Azov|Caspienne|Ionienne",
"Une mer, un océan ou un golfe qui borde l'Asie":"Pacifique|Indien|Rouge|Golfe Persique|Mer de Chine|Japon|Jaune|Bengale|Arabie|Caspienne|Okhotsk|Andaman|Java|Morte",
"Un détroit (ou un passage maritime)":"Gibraltar|Bosphore|Dardanelles|Béring|Ormuz|Malacca|Magellan|Bonifacio|Messine|Pas de Calais",
"Un lac (n'importe où dans le monde)":"Léman|Annecy|Bourget|Garde|Côme|Majeur|Constance|Victoria|Tanganyika|Malawi|Baïkal|Supérieur|Michigan|Titicaca|Loch Ness|Balaton|Serre-Ponçon|Der|Caspienne|Ontario|Érié|Huron|Tchad",
"Un lac de France (même partagé)":"Léman|Annecy|Bourget|Serre-Ponçon|Sainte-Croix|Vassivière|Gérardmer|Pavin|Salagou",
"Un désert":"Sahara|Gobi|Kalahari|Atacama|Namib|Thar|Néguev|Mojave|Sonora|Taklamakan|Ténéré|Simpson",
"Un État des États-Unis":"Californie|Texas|Floride|Alaska|Hawaï|Nevada|Arizona|Utah|Ohio|Maine|Oregon|Idaho|Iowa|Kansas|Vermont",
"Une région d'Italie":"Toscane|Sicile|Lombardie|Vénétie|Piémont|Ligurie|Campanie|Pouilles|Latium|Ombrie",
"Une région (communauté autonome) d'Espagne":"Catalogne|Andalousie|Galice|Pays basque|Aragon|Navarre|Baléares|Canaries|Madrid|Asturies",
"Un Land (région) d'Allemagne":"Bavière|Saxe|Hesse|Sarre|Berlin|Hambourg|Brême|Thuringe|Brandebourg",
"Un canton suisse":"Genève|Vaud|Valais|Berne|Zurich|Tessin|Fribourg|Neuchâtel|Jura|Lucerne",
}
def variants(i): return [norm(x) for x in [D[i]['n']]+D[i].get('al',[])]
miss=0;tot=0
for t,names in T.items():
    z=Q.get(t)
    if not z: print('QUESTION ABSENTE',t);continue
    K=cl(z);A=set(z['a']);bad=[]
    for n in names.split('|'):
        k=norm(n);tot+=1
        hits=[i for i,x in enumerate(D) if x['c'] in K and any(k in v for v in variants(i))]
        if not any(i in A for i in hits): bad.append(n+('(refusé)' if hits else '(absent)'));miss+=1
    if bad: print('##',t,':',', '.join(bad))
print('rappel',tot-miss,'/',tot)
# contrôles
dup=collections.Counter()
for z in J['q']:
    K=cl(z); names=collections.Counter(norm(x['n']) for x in D if x['c'] in K)
    d=[n for n,c in names.items() if c>1]
    if d: dup[tuple(sorted(K))]=d
    assert len(set(z['a']))==len(z['a'])>=6
print('doublons proposés',dict(dup))
if '-s' in sys.argv:
    random.seed(1)
    for z in J['q']:
        if z['c'] not in ('pays','capitale','departement','region'): print(z['t'],len(z['a']),':',' / '.join(D[i]['n'] for i in random.sample(z['a'],5)))
