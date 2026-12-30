# assemble les fiches rédigées (fiches_parts/*.txt : q|fam|vit|mange|rec|fait) -> fiches.json
import json,glob,re
A='/tmp/w/src/an/'
ids=[]
for dk in json.load(open(A+'decks.json')):
    for it in dk['items']:
        if it[0] not in ids: ids.append(it[0])
F={}
for f in sorted(glob.glob(A+'fiches_parts/*.txt')):
    for l in open(f).read().strip().split('\n'):
        p=l.split('|'); assert len(p)==6,(f,l); assert p[0] not in F,p[0]
        F[p[0]]=dict(zip(('fam','vit','mange','rec','fait'),(x.strip().replace("'",'’') for x in p[1:])))
FIX={('Q216815','fait'):'Malgré son poids, il peut bondir à environ 2,5 mètres de haut sans prendre d’élan.',
 ('Q35255','fait'):'On l’appelle aussi couguar ou lion des montagnes. C’est le mammifère sauvage le plus largement répandu d’Amérique.',
('Q29220','fait'):'C’est le plus petit des rhinocéros, qu’on appelle aussi le rhinocéros asiatique à deux cornes.',
 ('Q476930','fait'):'Son dos peut être gris, olive ou orangé, mais son ventre est blanc.'}
for (q,k),v in FIX.items(): F[q][k]=v
miss=[q for q in ids if q not in F]; extra=[q for q in F if q not in ids]
long=[(q,k,len(v)) for q,d in F.items() for k,v in d.items() if len(v)>160 or not v]
print(len(ids),'attendues',len(F),'fiches ; manquantes',miss,'; en trop',extra,'; trop longues/vides',long)
json.dump({q:F[q] for q in ids if q in F},open(A+'fiches.json','w'),ensure_ascii=False)
