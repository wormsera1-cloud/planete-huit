# effectifs complets des clubs faisant l'objet d'une question
import sys,json,collections
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
# clé : page en.wikipedia
CL={'psg':'Paris Saint-Germain FC','om':'Olympique de Marseille','ol':'Olympique Lyonnais','mon':'AS Monaco FC','ase':'AS Saint-Étienne',
'bor':'FC Girondins de Bordeaux','nan':'FC Nantes','lil':'Lille OSC','ren':'Stade Rennais FC','nic':'OGC Nice','len':'RC Lens','tfc':'Toulouse FC','mtp':'Montpellier HSC',
'str':'RC Strasbourg Alsace','aux':'AJ Auxerre','soc':'FC Sochaux-Montbéliard','met':'FC Metz',
'real':'Real Madrid CF','barca':'FC Barcelona','atm':'Atlético Madrid','val':'Valencia CF','sev':'Sevilla FC',
'juv':'Juventus FC','mil':'AC Milan','int':'Inter Milan','rom':'AS Roma','nap':'SSC Napoli','laz':'SS Lazio',
'bay':'FC Bayern Munich','dor':'Borussia Dortmund',
'mu':'Manchester United F.C.','mc':'Manchester City F.C.','liv':'Liverpool F.C.','che':'Chelsea F.C.','ars':'Arsenal F.C.','tot':'Tottenham Hotspur F.C.','new':'Newcastle United F.C.','avl':'Aston Villa F.C.','eve':'Everton F.C.','wha':'West Ham United F.C.','nfo':'Nottingham Forest F.C.',
'aja':'AFC Ajax','por':'FC Porto','ben':'S.L. Benfica'}
FRK='psg om ol mon ase bor nan lil ren nic len tfc mtp str aux soc met'.split()
r=sparql('SELECT ?n ?x WHERE { VALUES ?n {%s} ?a schema:name ?n; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?x }'%' '.join(json.dumps(v,ensure_ascii=False)+'@en' for v in CL.values()),'sq_ids')
n2q={x['n']:x['x'] for x in r}
QID={k:n2q.get(v) for k,v in CL.items()}
print({k:v for k,v in QID.items() if not v})
SQ={}
for k,q in QID.items():
    if not q: continue
    SQ[k]=sparql('SELECT DISTINCT ?p ?s ?y WHERE { ?p p:P54/ps:P54 wd:%s; wikibase:sitelinks ?s. FILTER(?s>=4) FILTER NOT EXISTS{?p wdt:P21 wd:Q6581072} OPTIONAL{?p wdt:P569 ?d BIND(YEAR(?d) AS ?y)} }'%q,'sq_'+k)
    print(k,len(SQ[k]),flush=True)
json.dump(QID,open(RAW+'sq_qid.json','w'))
