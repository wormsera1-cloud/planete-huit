#!/usr/bin/env python3
"""Reprise : reste de dico_geo_get2.py (cache) puis compléments."""
exec(open('/tmp/w/build/dico_geo_get2.py').read().replace("__name__=='__main__'","True").replace("fam('river',['Q4022','Q47521','Q573344','Q1267889'],20,8)","fam('river',['Q4022','Q47521','Q573344','Q1267889'],20)"))
# rivières françaises connues (un type à la fois : la requête groupée expirait)
fr=[]
for t in ['Q4022','Q47521','Q573344','Q1267889']:
    r=sq('riverfr_'+t,'SELECT DISTINCT ?i WHERE { ?i wdt:P17 wd:Q142; wdt:P31 wd:%s; wikibase:sitelinks ?s FILTER(?s>=8) }'%t)
    fr+=[qid(x['i']) for x in r or []]
batch('n_riverfr',fr,NAT,200); batch('alt_riverfr',fr,ALT,300)
seen=set(); todo={qid(x) for r in batch('n_riverfr',fr,NAT,200) for x in r.get('mouth','').split()}
for k in range(7):
    todo=sorted(todo-seen)
    if not todo: break
    seen|=set(todo)
    rs=batch('mouthfr%d'%k,todo,'SELECT ?i ?mo ?t ?fr WHERE { VALUES ?i {IDS} OPTIONAL{?i wdt:P403 ?mo} OPTIONAL{?i wdt:P31 ?t} OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} }',300)
    todo={qid(r['mo']) for r in rs if 'mo' in r}
print('FIN3')
