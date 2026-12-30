# iNaturalist Open Data : espèces du jeu sans photo → identifiants de taxon
import json,gzip,os
S='/tmp/w/src/an/';T=[x for x in json.load(open(S+'imgs.json')) if not os.path.exists(S+'ph/'+x['q']+'.webp')]
W={x['la']:x['q'] for x in T};got={}
SY={'Bison bonasus':'Bos bonasus','Puma yagouaroundi':'Herpailurus yagouaroundi','Taurotragus oryx':'Tragelaphus oryx','Macropus rufus':'Osphranter rufus','Vicugna pacos':'Lama pacos','Bubulcus ibis':'Ardea ibis','Leptoptilos crumeniferus':'Leptoptilos crumenifer','Strigops habroptila':'Strigops habroptilus'}
for a,b in SY.items():
    if a in W: W[b]=W.pop(a)
for l in gzip.open('/tmp/taxa.gz','rt'):
    p=l.rstrip('\n').split('\t')
    if p[4] in W and p[5]=='true' and (p[4] not in got or p[3]=='species'): got[p[4]]=p[0]
print(len(T),len(got),[k for k in W if k not in got]);json.dump({v:W[k] for k,v in got.items()},open(S+'inat_tax.json','w'))
