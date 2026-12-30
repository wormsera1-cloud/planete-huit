import json,os,sys,time,subprocess,urllib.parse
O='/tmp/w/build/data/fusgeo/'
UA='planete-huit-build/1.0'
def sq(name,sp):
    f=O+name+'.json'
    if os.path.exists(f): return
    for i in range(4):
        r=subprocess.run(['curl','-s','-m','90','https://query.wikidata.org/sparql','-H','Accept: application/sparql-results+json','-A',UA,'--data-urlencode','query='+sp,'-o',f,'-w','%{http_code}'],capture_output=True,text=True)
        time.sleep(1.2)
        if r.stdout=='200':
            b=json.load(open(f))['results']['bindings'];print(name,len(b));return
        print(name,r.stdout);os.remove(f) if os.path.exists(f) else None;time.sleep(10*(i+1))
def wp(title):
    f=O+'wp_'+title.replace('/','_').replace(' ','_')+'.txt'
    if os.path.exists(f): return
    u='https://en.wikipedia.org/w/index.php?action=raw&title='+urllib.parse.quote(title.replace(' ','_'))
    for i in range(5):
        r=subprocess.run(['curl','-s','-m','60','-A',UA,'-w','\n%{http_code}',u],capture_output=True,text=True);time.sleep(4)
        t,_,code=r.stdout.rpartition('\n')
        if code=='200' and not t.lstrip().startswith('<!DOCTYPE'):
            if t.lstrip().lower().startswith('#redirect'):
                title2=t.split('[[')[1].split(']]')[0].split('#')[0]; u='https://en.wikipedia.org/w/index.php?action=raw&title='+urllib.parse.quote(title2.replace(' ','_')); continue
            open(f,'w').write(t);print(title,len(t),flush=True);return
        print('retry',title,code,flush=True);time.sleep(20*(i+1))
L='SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,mul,en". }'
sq('countries','SELECT ?c ?cLabel ?iso ?s WHERE { ?c wdt:P297 ?iso; wikibase:sitelinks ?s. '+L+'}')
sq('capitals','SELECT ?iso ?cap ?capLabel ?s WHERE { ?c wdt:P297 ?iso; wdt:P36 ?cap. ?cap wikibase:sitelinks ?s. '+L+'}')
sq('member','SELECT ?iso ?org WHERE { VALUES ?org {wd:Q458 wd:Q7184 wd:Q7785 wd:Q7172 wd:Q7159 wd:Q7768 wd:Q7795 wd:Q19771 wd:Q8908} ?c wdt:P297 ?iso; p:P463 ?st. ?st ps:P463 ?org. FILTER NOT EXISTS{?st pq:P582 ?e} FILTER NOT EXISTS{?st wikibase:rank wikibase:DeprecatedRank} }')
sq('dept','SELECT ?d ?dLabel ?code ?s ?pop ?capLabel ?caps ?regLabel WHERE { ?d wdt:P2586 ?code; wikibase:sitelinks ?s. FILTER NOT EXISTS{?d wdt:P576 ?x} OPTIONAL{?d wdt:P1082 ?pop} OPTIONAL{?d wdt:P36 ?cap. ?cap wikibase:sitelinks ?caps} OPTIONAL{?d wdt:P131 ?reg. ?reg wdt:P31 wd:Q36784} '+L+'}')
sq('regions','SELECT ?d ?dLabel ?s WHERE { ?d wdt:P31 wd:Q36784; wikibase:sitelinks ?s. FILTER NOT EXISTS{?d wdt:P576 ?x} '+L+'}')
sq('rivers','SELECT ?r ?rLabel ?s (MAX(?l) AS ?len) (GROUP_CONCAT(DISTINCT ?iso;separator=" ") AS ?cs) (GROUP_CONCAT(DISTINCT ?mL;separator="|") AS ?mouth) WHERE { ?r wdt:P31 ?t; wikibase:sitelinks ?s. VALUES ?t {wd:Q4022 wd:Q573344 wd:Q47521} FILTER(?s>=55) OPTIONAL{?r wdt:P2043 ?l} OPTIONAL{?r wdt:P17 ?c. ?c wdt:P297 ?iso} OPTIONAL{?r wdt:P403 ?m. ?m rdfs:label ?mL FILTER(lang(?mL)="fr")} SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,mul,en". ?r rdfs:label ?rLabel.} } GROUP BY ?r ?rLabel ?s ORDER BY DESC(?s) LIMIT 130')
sq('mounts','SELECT ?r ?rLabel ?s (MAX(?h) AS ?alt) (GROUP_CONCAT(DISTINCT ?iso;separator=" ") AS ?cs) (GROUP_CONCAT(DISTINCT ?tL;separator="|") AS ?types) WHERE { ?r wdt:P31 ?t; wikibase:sitelinks ?s. VALUES ?t {wd:Q8502 wd:Q8072 wd:Q169358 wd:Q159954 wd:Q1197120 wd:Q207326} FILTER(?s>=55) ?t rdfs:label ?tL FILTER(lang(?tL)="fr") OPTIONAL{?r wdt:P2044 ?h} OPTIONAL{?r wdt:P17 ?c. ?c wdt:P297 ?iso} SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,mul,en". ?r rdfs:label ?rLabel.} } GROUP BY ?r ?rLabel ?s ORDER BY DESC(?s) LIMIT 110')
sq('islands','SELECT ?r ?rLabel ?s (GROUP_CONCAT(DISTINCT ?iso;separator=" ") AS ?cs) (GROUP_CONCAT(DISTINCT ?wL;separator="|") AS ?water) WHERE { ?r wdt:P31 ?t; wikibase:sitelinks ?s. VALUES ?t {wd:Q23442} FILTER(?s>=70) OPTIONAL{?r wdt:P17 ?c. ?c wdt:P297 ?iso} OPTIONAL{?r wdt:P206 ?w. ?w rdfs:label ?wL FILTER(lang(?wL)="fr")} SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,mul,en". ?r rdfs:label ?rLabel.} } GROUP BY ?r ?rLabel ?s ORDER BY DESC(?s) LIMIT 140')
sq('seas','SELECT ?r ?rLabel ?s ?t WHERE { VALUES ?t {wd:Q165 wd:Q9430} ?r wdt:P31 ?t; wikibase:sitelinks ?s. FILTER(?s>=60) '+L+'} ORDER BY DESC(?s)')
for t in ['Equator','Tropic of Cancer','Tropic of Capricorn','List of metro systems','List of FIFA World Cup finals','List of Olympic Games host cities','Mediterranean Sea','Black Sea','Baltic Sea','Red Sea','Persian Gulf','Caspian Sea','List of UEFA European Championship finals','List of Africa Cup of Nations finals','List of FIFA World Cup hosts','Arctic Circle','Prime meridian','List of countries and territories where French is an official language','List of countries and territories where English is an official language','List of countries and territories where Spanish is an official language','List of current monarchies','Left- and right-hand traffic']:
    wp(t)
