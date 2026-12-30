# pays | titre en.wikipedia | nom francais | ! = tres connue
P='''FR|Paris!
FR|Marseille!
FR|Lyon!
FR|Toulouse!
FR|Nice!
FR|Nantes!
FR|Strasbourg!
FR|Montpellier!
FR|Bordeaux!
FR|Lille!
FR|Rennes
FR|Brest, France|Brest
FR|Le Havre
FR|Ajaccio
FR|Cannes!
FR|Biarritz
FR|Dijon
FR|Grenoble
GB|London|Londres!
GB|Manchester
GB|Liverpool
GB|Edinburgh|Édimbourg
IE|Dublin!
ES|Madrid!
ES|Barcelona|Barcelone!
ES|Seville|Séville!
ES|Valencia|Valence (Espagne)
ES|Bilbao
ES|Palma de Mallorca|Palma de Majorque
PT|Lisbon|Lisbonne!
PT|Porto
IT|Rome!
IT|Milan!
IT|Venice|Venise!
IT|Florence!
IT|Naples!
DE|Berlin!
DE|Munich!
DE|Hamburg|Hambourg
DE|Frankfurt|Francfort
BE|Brussels|Bruxelles!
BE|Bruges
NL|Amsterdam!
CH|Geneva|Genève!
CH|Zurich
AT|Vienna|Vienne!
CZ|Prague!
PL|Warsaw|Varsovie
PL|Kraków|Cracovie
HU|Budapest
GR|Athens|Athènes!
TR|Istanbul!
RU|Moscow|Moscou!
RU|Saint Petersburg|Saint-Pétersbourg
RU|Yakutsk|Iakoutsk
UA|Kyiv|Kiev
RO|Bucharest|Bucarest
BG|Sofia
RS|Belgrade
HR|Dubrovnik
DK|Copenhagen|Copenhague
SE|Stockholm!
NO|Oslo
NO|Tromsø
FI|Helsinki
IS|Reykjavík|Reykjavik
MC|Monaco!
US|New York City|New York!
US|Los Angeles!
US|Chicago!
US|San Francisco!
US|Las Vegas!
US|Miami!
US|Washington, D.C.|Washington!
US|Boston
US|Seattle
US|Houston
US|New Orleans|La Nouvelle-Orléans
US|Atlanta
US|Orlando, Florida|Orlando
US|Honolulu
US|Denver
US|Phoenix, Arizona|Phoenix
US|Anchorage, Alaska|Anchorage
CA|Montreal|Montréal!
CA|Toronto!
CA|Vancouver
CA|Quebec City|Québec
MX|Mexico City|Mexico!
MX|Cancún
CU|Havana|La Havane!
DO|Punta Cana
PA|Panama City|Panama
CO|Bogotá|Bogota
VE|Caracas
EC|Quito
PE|Lima
PE|Cusco|Cuzco
BO|La Paz
CL|Santiago|Santiago du Chili
AR|Buenos Aires!
AR|Ushuaia
BR|Rio de Janeiro!
BR|São Paulo!
BR|Brasília|Brasilia
BR|Manaus
MA|Marrakesh|Marrakech!
MA|Casablanca!
MA|Rabat
MA|Fez, Morocco|Fès
DZ|Algiers|Alger!
TN|Tunis
EG|Cairo|Le Caire!
SN|Dakar!
CI|Abidjan
ML|Bamako
ML|Timbuktu|Tombouctou
NG|Lagos
CD|Kinshasa
ET|Addis Ababa|Addis-Abeba
KE|Nairobi
TZ|Zanzibar City|Zanzibar
ZA|Cape Town|Le Cap
ZA|Johannesburg
MG|Antananarivo
IL|Jerusalem|Jérusalem!
IL|Tel Aviv|Tel-Aviv
LB|Beirut|Beyrouth
SA|Mecca|La Mecque!
SA|Riyadh|Riyad
AE|Dubai|Dubaï!
AE|Abu Dhabi|Abou Dabi
QA|Doha
IR|Tehran|Téhéran
IQ|Baghdad|Bagdad
AF|Kabul|Kaboul
UZ|Samarkand|Samarcande
PK|Karachi
IN|Mumbai!
IN|Delhi!
IN|Agra
NP|Kathmandu|Katmandou
BD|Dhaka|Dacca
MV|Malé
TH|Bangkok!
TH|Phuket City|Phuket
VN|Hanoi|Hanoï
VN|Ho Chi Minh City|Hô-Chi-Minh-Ville
MY|Kuala Lumpur
SG|Singapore|Singapour!
ID|Jakarta
PH|Manila|Manille
CN|Beijing|Pékin!
CN|Shanghai!
CN|Hong Kong!
CN|Wuhan
CN|Chongqing
CN|Lhasa|Lhassa
CN|Xi'an
MN|Ulaanbaatar|Oulan-Bator
KR|Seoul|Séoul!
KR|Busan|Pusan
KP|Pyongyang
JP|Tokyo!
JP|Kyoto!
JP|Osaka
JP|Hiroshima
JP|Sapporo
TW|Taipei
AU|Sydney!
AU|Melbourne
NZ|Auckland
NZ|Wellington
PF|Papeete
NC|Nouméa
RE|Saint-Denis, Réunion|Saint-Denis de La Réunion
MQ|Fort-de-France
GL|Nuuk'''
PANEL=[]
for l in P.split('\n'):
    k=int(l.endswith('!')); a=l.rstrip('!').split('|')
    PANEL.append(dict(z=a[0],en=a[1],nom=a[2] if len(a)>2 else a[1],k=k))
