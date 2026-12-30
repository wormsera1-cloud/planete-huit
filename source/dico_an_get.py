# notoriété (sitelinks) des ajouts : espèces d'extra3.txt et articles fr des génériques
import json
from dico_an_wd import q
R='/tmp/w/src/fus/v2/raw/an/'
s=sorted({x for l in open(R+'extra3.txt').read().split('\n') if l for x in l.split('|')[1].split('/')})
r=q('SELECT ?n ?x ?s WHERE{VALUES ?n {%s} ?x wdt:P225 ?n; wikibase:sitelinks ?s}'%' '.join(json.dumps(x) for x in s),'sci3.json');print(len(r))
T={'Cerf':'Cervidae','Flamant':'Flamant','Écureuil':'Écureuil','Pétrel':'Pétrel','Puffin':'Puffin','Ibis':'Ibis','Mamba':'Mamba','Tatou':'Tatou','Albatros':'Albatros','Perruche':'Perruche','Loriquet':'Loriquet',
 'Campagnol':'Campagnol','Alpaga':'Alpaga','Luciole':'Lampyridae','Scorpion':'Scorpion','Méduse':'Méduse (animal)','Mygale':'Mygale','Fourmi':'Fourmi','Fourmilier':'Fourmilier','Bongare':'Bungarus','Mocassin':'Agkistrodon','Taïpan':'Taïpan','Limule':'Limule','Bardot':'Bardot (hybride)','Termite':'Termite','Être humain':'Homo sapiens','Cachalot':'Cachalot'}
r=q('SELECT ?t ?x ?s WHERE{VALUES ?t {%s} ?a schema:name ?t; schema:isPartOf <https://fr.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?s}'%' '.join(json.dumps(t,ensure_ascii=False)+'@fr' for t in T.values()),'tit_c.json')
S={x['t']:int(x['s']) for x in r}
out={n:S.get(t,0) for n,t in T.items()};print(out)
json.dump(out,open(R+'pop_gen.json','w'),ensure_ascii=False)

X={'Flamant':'Phoenicopteridae','Écureuil':'Sciuridae','Pétrel':'Procellariidae','Puffin':'Puffinus','Ibis':'Threskiornithidae','Mamba':'Dendroaspis','Tatou':'Dasypodidae|Cingulata','Albatros':'Diomedeidae','Perruche':'Psittacula','Loriquet':'Loriinae|Loriini','Campagnol':'Arvicolinae|Microtus','Scorpion':'Scorpiones','Mygale':'Mygalomorphae|Theraphosidae','Taïpan':'Oxyuranus','Limule':'Limulus polyphemus|Limulidae','Cachalot':'Physeter macrocephalus','Bardot':'Equus hinnus','Mocassin':'Agkistrodon'}
r=q('SELECT ?n ?x ?s WHERE{VALUES ?n {%s} ?x wdt:P225 ?n; wikibase:sitelinks ?s}'%' '.join(json.dumps(s) for v in X.values() for s in v.split('|')),'tax_c.json')
S={}
for x in r: S[x['n']]=max(S.get(x['n'],0),int(x['s']))
for n,v in X.items(): out[n]=max([out.get(n,0)]+[S.get(s,0) for s in v.split('|')])
print({n:out[n] for n in X})
json.dump(out,open(R+'pop_gen.json','w'),ensure_ascii=False)
