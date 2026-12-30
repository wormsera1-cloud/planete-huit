import sys;sys.path.insert(0,'/tmp/w/build')
from wd import q
M={'Indian flying fox':'Pteropus giganteus','Sperm whale':'Physeter catodon','Capybara':'Hydrochoerus hydrochaeris','Snow leopard':'Uncia uncia','Cat':'Felis catus','Horse':'Equus caballus','Cattle':'Bos taurus','Sheep':'Ovis aries','Goat':'Capra hircus','Donkey':'Equus asinus','Alpaca':'Vicugna pacos','Western cattle egret':'Bubulcus ibis','Marabou stork':'Leptoptilos crumeniferus','Dodo':'Raphus cucullatus','Green iguana':'Iguana iguana','Pond slider':'Trachemys scripta','Tuatara':'Sphenodon punctatus','Dog':'Canis familiaris','Giraffe':'Giraffa camelopardalis'}
v=' '.join('"%s"@en'%k for k in M)
sp='SELECT ?nm ?x ?s (SAMPLE(?st) AS ?iu) (SAMPLE(?im) AS ?img) WHERE { VALUES ?nm {'+v+'} ?a schema:name ?nm; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x. ?x wikibase:sitelinks ?s. OPTIONAL{?x wdt:P141 ?st} OPTIONAL{?x wdt:P18 ?im} } GROUP BY ?nm ?x ?s'
print(q(sp,'d.tsv'))
import json
o={}
for l in open('d.tsv').read().split('\n')[1:]:
    if l:
        n,x,s,iu,im=l.split('\t'); o[M[n.split('"')[1]]]=dict(q=x.strip('<>').split('/')[-1],s=int(s.split('^')[0].strip('"')),iu=iu.strip('<>').split('/')[-1],img=im.strip('<>'))
json.dump(o,open('d.json','w'));print(len(o),set(M.values())-set(o));print({k:(v['s'],v['iu']) for k,v in o.items()})
