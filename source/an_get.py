import sys;sys.path.insert(0,'/tmp/w/build')
import pyreadr,json,csv,os,time
from wd import q
d=list(pyreadr.read_r('amniota.rda').values())[0]
n=(d.Genus+' '+d.Species).drop_duplicates().tolist()
rep=['Panthera uncia','Neophoca cinerea','Vicugna vicugna','Vicugna pacos','Lama glama','Camelus dromedarius','Camelus bactrianus','Felis catus','Canis lupus','Canis familiaris','Bos taurus','Ovis aries','Capra hircus','Equus caballus','Equus asinus','Sus domesticus','Oryctolagus cuniculus','Giraffa camelopardalis','Balaenoptera musculus','Orcinus orca','Ailuropoda melanoleuca','Neomonachus schauinslandi','Bubo scandiacus','Leucogeranus leucogeranus','Aptenodytes forsteri']
n=sorted(set(n)|set(rep)); print(len(n))
B=[n[i:i+600] for i in range(0,len(n),600)]
for i,b in enumerate(B):
    f=f'b/{i}.tsv'; os.makedirs('b',exist_ok=True)
    if os.path.exists(f) and os.path.getsize(f)>50 and 'SPARQL-QUERY' not in open(f).read(20): continue
    v=' '.join('"'+x+'"' for x in b)
    r=q('SELECT ?x ?n ?s WHERE { VALUES ?n {'+v+'} ?x wdt:P225 ?n; wikibase:sitelinks ?s FILTER(?s>=25)}',f)
    if r is None: print('échec',i)
    time.sleep(1)
