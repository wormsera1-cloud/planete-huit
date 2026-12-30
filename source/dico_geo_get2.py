#!/usr/bin/env python3
"""Éléments naturels, subdivisions et métros (cache dans src/fus/v2/raw/geo/)."""
exec(open('/tmp/w/build/dico_geo_get.py').read().split("if __name__")[0])
def subs(name,root): return [qid(r['t']) for r in sq('sub_'+name,'SELECT ?t WHERE { ?t wdt:P279* wd:%s }'%root)]
def ids(name,types,minsl,extra='',size=40):
    return [qid(r['i']) for r in batch(name,types,'SELECT DISTINCT ?i WHERE { VALUES ?t {IDS} ?i wdt:P31 ?t; wikibase:sitelinks ?s FILTER(?s>=%d) %s }'%(minsl,extra),size)]
NAT='''SELECT ?i ?s (SAMPLE(?fr) AS ?f) (SAMPLE(?mul) AS ?m) (SAMPLE(?en) AS ?e) (GROUP_CONCAT(DISTINCT ?iso;separator=" ") AS ?cs) (GROUP_CONCAT(DISTINCT ?t;separator=" ") AS ?ts) (SAMPLE(?co) AS ?coord) (GROUP_CONCAT(DISTINCT ?mo;separator=" ") AS ?mouth) (GROUP_CONCAT(DISTINCT ?ct;separator=" ") AS ?conts) (MAX(?len) AS ?length) (MAX(?el) AS ?elev) (MAX(?ar) AS ?area) (GROUP_CONCAT(DISTINCT ?rg;separator=" ") AS ?ranges) (GROUP_CONCAT(DISTINCT ?w;separator=" ") AS ?waters) WHERE { VALUES ?i {IDS} ?i wikibase:sitelinks ?s.
 OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?i rdfs:label ?mul FILTER(lang(?mul)="mul")} OPTIONAL{?i rdfs:label ?en FILTER(lang(?en)="en")}
 OPTIONAL{?i wdt:P17 ?c. ?c wdt:P297 ?iso} OPTIONAL{?i wdt:P31 ?t} OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?i wdt:P403 ?mo} OPTIONAL{?i wdt:P30 ?ct}
 OPTIONAL{?i p:P2043/psn:P2043/wikibase:quantityAmount ?len} OPTIONAL{?i p:P2044/psn:P2044/wikibase:quantityAmount ?el} OPTIONAL{?i p:P2046/psn:P2046/wikibase:quantityAmount ?ar}
 OPTIONAL{?i wdt:P4552 ?rg} OPTIONAL{?i wdt:P206 ?w} } GROUP BY ?i ?s'''
def fam(name,types,minsl,frmin=None):
    a=ids(name,types,minsl)
    if frmin: a+=ids(name+'fr',types,frmin,'?i wdt:P17 wd:Q142.')
    batch('n_'+name,a,NAT,200); batch('alt_'+name,a,ALT,300)
    print('==',name,len(set(a)),flush=True)
    return a
if __name__=='__main__':
    riv=fam('river',['Q4022','Q47521','Q573344','Q1267889'],20,8)
    fam('mount',sorted(set(subs('volc','Q8072')+['Q8502','Q207326','Q1197120','Q8072'])),20,10)
    fam('range',['Q46831','Q1437459','Q2624046'],20,10)
    fam('isle',sorted(set(subs('island','Q23442')+subs('archi','Q33837'))),20,10)
    fam('lake',subs('lake','Q23397'),25,10)
    fam('desert',subs('desert','Q8514'),20)
    fam('sea',['Q165','Q9430','Q1322134','Q37901','Q39594','Q204894','Q986177'],20)
    for n,t in (('usstate',['Q35657']),('itreg',['Q16110','Q1710033']),('esreg',['Q10742','Q16532593']),('deland',['Q1221156','Q42744322']),('chcant',['Q23058']),('caprov',['Q11828004','Q9357527']),('beprov',['Q83116']),('frmass',['Q46831'])):
        if n!='frmass': fam(n,t,15)
    m=sq('metros','SELECT DISTINCT ?m ?c ?mL WHERE { ?m wdt:P31/wdt:P279* wd:Q5503. ?m wdt:P931|wdt:P276|wdt:P131 ?c. OPTIONAL{?m rdfs:label ?mL FILTER(lang(?mL)="fr")} FILTER NOT EXISTS{?m wdt:P576 ?x} }')
    # embouchures en chaîne jusqu'à la mer
    seen=set()
    todo={qid(x) for r in batch('n_river',riv,NAT,200) for x in r.get('mouth','').split()}
    for k in range(7):
        todo=sorted(todo-seen)
        if not todo: break
        seen|=set(todo)
        rs=batch('mouth%d'%k,todo,'SELECT ?i ?mo ?t ?fr WHERE { VALUES ?i {IDS} OPTIONAL{?i wdt:P403 ?mo} OPTIONAL{?i wdt:P31 ?t} OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} }',300)
        todo={qid(r['mo']) for r in rs if 'mo' in r}
    print('FIN')
