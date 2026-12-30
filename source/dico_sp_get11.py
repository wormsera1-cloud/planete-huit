# compléments : anciens des clubs français, clubs/stades/rugbymen célèbres absents
import sys,json,glob
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
def load(p):
    o=[]
    for f in glob.glob(RAW+p): o+=json.load(open(f))
    return o
sel=json.load(open(RAW+'f_sel2.json'))
FRK=set('psg om ol mon ase bor nan lil ren nic len tfc mtp str aux soc met rei bre lor cae hac bas gui ang tro acn'.split())
S={}
for k in FRK:
    for r in load(f'sq_{k}.json'):
        if int(r['s'])>=10: S[r['p']]=int(r['s'])
have={r['p'] for r in load('f_att_*.json')}
new=set(S)-have;print('anciens à ajouter',len(new))
if new:
    for p in new: sel[p]=S[p]
    batched(new,300,'SELECT ?p ?c WHERE { VALUES ?p {@V} ?p p:P54/ps:P54 ?c }','f_p54')
    batched(new,350,'SELECT ?p ?k ?v WHERE { VALUES ?p {@V} { ?p wdt:P569 ?v BIND("b" AS ?k) } UNION { ?p wdt:P413 ?v BIND("pos" AS ?k) } UNION { ?p wdt:P1532 ?v BIND("sp" AS ?k) } UNION { ?p wdt:P27 ?v BIND("nat" AS ?k) } UNION { ?p wdt:P21 ?v BIND("sex" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="fr") BIND("fr" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="en") BIND("en" AS ?k) } UNION { ?p rdfs:label ?v FILTER(lang(?v)="mul") BIND("mul" AS ?k) } UNION { ?p skos:altLabel ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } UNION { ?p wdt:P1449 ?v FILTER(lang(?v)="fr") BIND("al" AS ?k) } }','f_att')
    json.dump(sel,open(RAW+'f_sel2.json','w'))
LB='OPTIONAL{?x rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?x rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?x rdfs:label ?mul FILTER(lang(?mul)="mul")}'
def titles(l,extra,name):
    return sparql('SELECT ?n ?x ?s ?fr ?en ?mul ?z ?y WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?s. %s '%(' '.join(json.dumps(v,ensure_ascii=False)+'@en' for v in l.split('|')),extra)+LB+' }',name)
CL='Boca Juniors|San Lorenzo de Almagro|Club Atlético Independiente|River Plate|Racing Club de Avellaneda|Estudiantes de La Plata|Newell\'s Old Boys|Chamois Niortais F.C.|Girona FC|Deportivo Alavés|US Orléans|FC Gueugnon|LB Châteauroux|Grenoble Foot 38|Nîmes Olympique|Valenciennes FC|AC Ajaccio|Gazélec Ajaccio|Dijon FCO|Amiens SC|Clermont Foot|Stade Lavallois|Red Star F.C.|Paris FC|CS Sedan Ardennes|US Créteil-Lusitanos|FC Istres|AC Arlésien|US Boulogne|FC Martigues|Sporting Toulon Var|AS Cannes|Pau FC|Rodez AF|FC Annecy|USL Dunkerque|US Quevilly-Rouen Métropole|FC Rouen|FC Mulhouse|Angoulême Charente FC|SO Cholet|US Concarneau|Vannes OC|FC Sète 34|Le Mans FC|Tours FC|Évian Thonon Gaillard F.C.|AS Béziers|SM Caen|Luzenac AP|US Avranches|Olympique Alès|Braga|S.C. Braga|Vitória S.C.|Boavista F.C.|AZ Alkmaar|FC Twente|FC Utrecht|Celta de Vigo|Athletic Bilbao|Real Sociedad|Real Betis|RCD Espanyol|RCD Mallorca|Málaga CF|Flamengo|CR Flamengo|Santos FC|Sociedade Esportiva Palmeiras|Sport Club Corinthians Paulista|São Paulo FC|Fluminense FC|Botafogo de Futebol e Regatas|Grêmio Foot-Ball Porto Alegrense|Al Hilal SFC|Al Nassr FC|Al-Ittihad Club (Jeddah)|Inter Miami CF|LA Galaxy|Galatasaray S.K. (football)|Fenerbahçe S.K. (football)|Beşiktaş J.K.|Olympiacos F.C.|Panathinaikos F.C.|FC Red Bull Salzburg|BSC Young Boys|FC Basel|Club Brugge KV|R.S.C. Anderlecht|Standard Liège|FC Shakhtar Donetsk|FC Dynamo Kyiv|Red Star Belgrade|GNK Dinamo Zagreb|Al Ahly SC|Espérance Sportive de Tunis'
titles(CL,'BIND("" AS ?y) OPTIONAL{?x wdt:P17/wdt:P297 ?z}','extra_clubs')
ST='San Siro|City of Manchester Stadium|Juventus Stadium|Stadio Diego Armando Maradona|Stadio Olimpico|Metropolitano Stadium|Camp Nou|Santiago Bernabéu|Wembley Stadium|Stade Roland Garros|Allianz Arena|Westfalenstadion|Old Trafford|Anfield|Emirates Stadium|Tottenham Hotspur Stadium|Twickenham Stadium|Millennium Stadium|Celtic Park|Maracanã Stadium|La Bombonera|Estadio Azteca|Stade Geoffroy-Guichard|Signal Iduna Park|Estádio da Luz|Estádio do Dragão|Johan Cruyff Arena|Stade Louis II|Stade Jean-Bouin (Paris)|Paris La Défense Arena|Stade Marcel-Deflandre|Stade Ernest-Wallon|Stade Chaban-Delmas'
titles(ST,'BIND("" AS ?y) OPTIONAL{?x wdt:P17/wdt:P297 ?z}','extra_stades')
RG='Antoine Dupont|Thomas Ramos|Grégory Alldritt|Damian Penaud|Romain Ntamack|Matthieu Jalibert|Gaël Fickou|Charles Ollivon|Louis Bielle-Biarrey|Cyril Baille|Julien Marchand|Peato Mauvaka|Uini Atonio|Thibaud Flament|Emmanuel Meafou|François Cros|Anthony Jelonch|Yoram Moefana|Maxime Lucu|Jonathan Danty|Cameron Woki|Paul Willemse|Sébastien Chabal|Frédéric Michalak|Serge Blanco|Philippe Sella|Fabien Galthié|Raphaël Ibañez|Thierry Dusautoir|Christophe Dominici|Vincent Clerc|Maxime Médard|Dimitri Yachvili|Morgan Parra|Wesley Fofana|Teddy Thomas|Virimi Vakatawa|Guilhem Guirado|Louis Picamoles|Imanol Harinordoquy|Fabien Pelous|Jean-Pierre Rives|Olivier Magne|Christophe Lamaison|Thomas Castaignède|Philippe Saint-André|Abdelatif Benazzi|Walter Spanghero|André Herrero|Melvyn Jaminet|Nolann Le Garrec|Théo Attissogbe|Oscar Jegou|Mickaël Guillard|Jean-Baptiste Gros|Gabin Villière|Paul Boudehent|Alexandre Roumat|Sekou Macalou|Posolo Tuilagi|Hugo Auradou|Émilien Gailleton|Nicolas Depoortère|Pierre-Louis Barassi|Ethan Dumortier|Romain Taofifénua|Dylan Cretin|Baptiste Couilloud|Brice Dulin|Demba Bamba|Mohamed Haouas'
titles(RG,'OPTIONAL{?x wdt:P569 ?d BIND(YEAR(?d) AS ?y)} BIND("FR" AS ?z)','extra_rugby')
