# Explications affichées par le bouton « i » : id -> (type, texte). Types : T total, H par habitant, P proportion, M mesure, I note/indice
EXPL={}
def _e(k,s):
    for l in s.strip().split('\n'):
        i,t=l.split('|',1); EXPL[i.strip()]=(k,t.strip())
_e('T','''
superficie|Toute la surface du pays, terres et eaux intérieures comprises.
petit|La même surface totale, mais classée à l’envers : le plus petit pays du monde est numéro 1.
cotes|Longueur totale du bord de mer. Un pays sans accès à la mer a 0 et marque 100 points.
frontieres|Longueur de toutes les frontières terrestres mises bout à bout. Une île sans frontière marque 100 points.
voisins|Combien de pays différents touchent ce pays par la terre. Une frontière en mer ne compte pas.
unesco|Nombre de lieux inscrits au patrimoine mondial de l’UNESCO, culturels et naturels.
population|Nombre total de personnes qui vivent dans le pays.
refugies|Nombre de personnes réfugiées qui vivent dans ce pays, et non celles qui en partent.
pib|Toute la richesse produite par le pays en un an, convertie en dollars.
exportations|Valeur de tout ce que le pays vend à l’étranger en un an, biens et services.
importations|Valeur de tout ce que le pays achète à l’étranger en un an, biens et services.
reserves|L’or et les devises étrangères gardés par la banque centrale.
petrole|Pétrole sorti du sol chaque jour. Ne pas confondre avec les réserves, encore dans le sol.
respetrole|Pétrole encore dans le sol et que l’on sait exploiter. Ne pas confondre avec la production.
gaz|Gaz naturel extrait en un an.
charbon|Charbon extrait des mines en un an.
solaire|Électricité produite par les panneaux solaires en un an, pour tout le pays.
eolien|Électricité produite par les éoliennes en un an, pour tout le pays.
hydro|Électricité produite par les barrages en un an, pour tout le pays.
nucleaire|Électricité produite par les centrales nucléaires en un an, pour tout le pays.
co2|Tout le CO₂ émis par le pays en un an par le pétrole, le gaz, le charbon et le ciment.
eau|Toute l’eau douce qui se renouvelle chaque année : pluies, rivières et nappes.
aeroports|Nombre de terrains où un avion peut se poser, petits aérodromes compris.
heliports|Nombre de terrains réservés aux hélicoptères.
rail|Longueur totale des voies ferrées du pays.
navires|Nombre de bateaux de commerce immatriculés dans le pays, même s’ils appartiennent à des étrangers.
ports|Nombre de ports de mer recensés.
mobiles|Nombre total d’abonnements ou de cartes prépayées. Une personne peut en avoir plusieurs.
peche|Poissons et fruits de mer sauvages pêchés en un an, élevage non compris.
aquaculture|Poissons, crustacés, coquillages et algues d’élevage produits en un an.
mammiferes|Combien d’espèces de mammifères vivant dans ce pays sont menacées de disparition.
oiseaux|Combien d’espèces d’oiseaux vivant dans ce pays sont menacées de disparition.
tourisme|Nombre de visiteurs étrangers qui passent au moins une nuit dans le pays en un an.
budgetmil|Tout l’argent dépensé pour l’armée en un an, en dollars. Voir aussi l’effort militaire, qui est une part de la richesse.
soldats|Nombre de militaires en service, forces paramilitaires comprises.
investissements|Argent que des entreprises étrangères ont investi dans le pays en un an, moins ce qu’elles ont retiré.
avion|Passagers transportés en un an par les compagnies aériennes du pays, et non ceux qui passent par ses aéroports.
conteneurs|Nombre de conteneurs chargés ou déchargés dans les ports du pays en un an.
satellites|Tous les satellites et engins envoyés dans l’espace par le pays depuis 1957, même ceux qui ne fonctionnent plus.
brevets|Nombre de brevets d’invention demandés en un an par des habitants du pays.
seismes|Nombre de tremblements de terre ayant causé des dégâts importants depuis 1900.
medailles|Toutes les médailles d’été additionnées depuis 1896 : or, argent et bronze.
or_hiver|Seulement les médailles d’or, et seulement aux Jeux d’hiver, depuis 1924.
nobel|Nombre de lauréats du prix Nobel rattachés au pays depuis 1901, toutes disciplines.
milliardaires|Nombre d’habitants ou citoyens dont la fortune dépasse un milliard de dollars.
langues|Nombre de langues encore parlées dans le pays, langues locales comprises.
iles|Nombre d’îles et d’îlots, y compris les plus petits. Le comptage varie d’un pays à l’autre.
voitures|Voitures et utilitaires assemblés dans le pays en un an, quelle que soit la marque.
vin|Vin fabriqué dans le pays en un an. Ne pas confondre avec ce que les habitants boivent.
fromage|Fromage fabriqué dans le pays en un an, tous types.
huileolive|Huile d’olive fabriquée dans le pays en un an.
tennis|On additionne les points ATP de tous les joueurs du pays classés dans les 200 premiers mondiaux. Avoir beaucoup de joueurs aide, avoir des champions aide encore plus.
''')
_e('H','''
densite|Nombre d’habitants divisé par la surface. Un petit pays très peuplé est donc bien classé.
vide|Nombre d’habitants par km², classé à l’envers : le pays où il y a le plus de place par personne est numéro 1.
fecondite|Nombre moyen d’enfants qu’une femme aurait au cours de sa vie.
medecins|Nombre de médecins pour 1 000 habitants, et non le nombre total de médecins.
alcool|Quantité moyenne d’alcool pur bue par adulte en un an, toutes boissons confondues.
biere|Alcool pur bu sous forme de bière, en moyenne par adulte. C’est la consommation, pas la production.
vinbu|Alcool pur bu sous forme de vin, en moyenne par adulte. C’est la consommation, pas la production.
pibhab|Richesse produite divisée par le nombre d’habitants, corrigée du coût de la vie dans chaque pays.
elec_hab|Électricité produite en un an divisée par le nombre d’habitants.
co2hab|CO₂ émis en un an divisé par le nombre d’habitants.
carnivores|Viande disponible par personne en un an. C’est la consommation, pas la production.
poissonm|Poisson et fruits de mer disponibles par personne en un an.
calories|Nourriture disponible par personne et par jour, en calories, gaspillage compris.
criminalite|Nombre d’homicides en un an pour 100 000 habitants. Les vols et autres délits ne comptent pas.
science|Articles scientifiques publiés en un an, pour un million d’habitants.
''')
_e('P','''
foret|Part du territoire couverte de forêt, en %. Un petit pays très boisé passe donc devant un grand.
cultures|Part du territoire que l’on laboure et sème chaque année, en %.
croissance_pop|De combien la population augmente en un an, en %. Peut être négatif si elle baisse.
urbain|Part des habitants qui vivent en ville, en %.
obesite|Part des adultes en situation d’obésité, en %.
tabac|Part des adultes qui fument ou consomment du tabac, en %.
education|Argent public dépensé pour l’école et les universités, en % de la richesse du pays.
inflation|De combien les prix ont augmenté en un an, en %. Le numéro 1 est le pays où les prix montent le plus vite.
chomage|Taux de chômage : sur 100 personnes qui travaillent ou cherchent un emploi, combien n’en ont pas. Ce n’est pas le nombre de chômeurs. Le numéro 1 est le pays le plus touché.
transferts|Argent envoyé au pays par ceux qui sont partis vivre à l’étranger, en % de la richesse du pays.
armee|Dépenses pour l’armée en % de la richesse du pays, et non en montant total.
renouv|Part de l’électricité produite par l’eau, le vent, le soleil et les autres énergies renouvelables, en %.
internet|Part des habitants qui utilisent Internet, en %.
femmes|Part des sièges occupés par des femmes à la chambre basse du Parlement, en %.
''')
_e('M','''
sommet|Altitude du point le plus haut du pays, territoires éloignés compris.
altitude|Altitude moyenne de tout le territoire, et non celle du plus haut sommet.
nord|Distance à l’équateur, vers le nord comme vers le sud, mesurée au centre du pays.
equateur|Distance à l’équateur mesurée au centre du pays. Le plus proche de l’équateur est numéro 1.
age|Âge médian : la moitié des habitants est plus vieille, l’autre moitié plus jeune.
jeune|Âge médian classé à l’envers : le pays dont les habitants sont les plus jeunes est numéro 1.
esperance|Nombre d’années qu’un nouveau-né peut espérer vivre dans les conditions actuelles.
air|Quantité moyenne de particules fines dans l’air. Le numéro 1 est le pays le plus pollué.
taille|Taille moyenne à l’âge adulte des hommes nés en 1996.
travail|Heures travaillées en un an, en moyenne par personne qui a un emploi.
pluie|Quantité de pluie et de neige tombée en un an, en moyenne sur tout le pays.
sec|Pluie tombée en un an, classée à l’envers : le pays où il pleut le moins est numéro 1.
chaud|Température moyenne sur toute l’année et tout le pays, jour et nuit compris.
froid|Température moyenne de l’année, classée à l’envers : le pays le plus froid est numéro 1.
passeport|Nombre de destinations où l’on peut aller sans demander de visa à l’avance avec ce passeport.
''')
_e('I','''
inegalites|Indice de Gini : 0 si tout le monde gagnait pareil, 100 si une seule personne avait tout. Le numéro 1 est le pays le plus inégal.
bonheur|Note moyenne de 0 à 10 que les habitants donnent à leur propre vie dans un sondage mondial.
idh|Note de 0 à 1 qui combine espérance de vie, études et niveau de revenu.
integrite|Note de 0 à 100 donnée par des experts. Le numéro 1 est le pays perçu comme le moins corrompu.
football|Points du classement mondial FIFA de l’équipe nationale masculine.
football_f|Points du classement mondial FIFA de l’équipe nationale féminine.
rugby|Points du classement World Rugby de l’équipe nationale masculine à XV.
basket|Points du classement mondial FIBA de l’équipe nationale masculine.
''')
def expl(c):
    if c['id'] in EXPL: return EXPL[c['id']]
    t=c['t']
    if c.get('u')=='têtes': return 'T',f'Nombre total de {c["n"].lower().replace(" d’élevage","")} élevés dans le pays. Les animaux sauvages ne comptent pas.'
    if c.get('u')=='tonnes': return 'T',f'{t}, en un an et dans tout le pays, en tonnes. C’est la production, pas la consommation.'
    raise SystemExit('explication manquante '+c['id'])
