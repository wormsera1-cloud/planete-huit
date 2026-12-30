#!/usr/bin/env python3
"""Télécharge les données Wikidata de « La fusée » géo dans src/fus/v2/raw/geo/ (cache : relançable)."""
import json,os,subprocess,time,re,sys
R='/tmp/w/src/fus/v2/raw/geo/'
UA='planete-huit-build/1.0 (free educational game)'
def sq(name,sp):
    f=R+name+'.json'
    if os.path.exists(f):
        try: return L(name)
        except Exception: os.remove(f)
    for i in range(6):
        r=subprocess.run(['curl','-s','-m','100','-D',R+'.hdr','https://query.wikidata.org/sparql','-H','Accept: application/sparql-results+json','-A',UA,'--data-urlencode','query='+sp,'-o',f,'-w','%{http_code}'],capture_output=True,text=True)
        time.sleep(3)
        if r.stdout=='200':
            try: n=len(L(name)); print(name,n,flush=True); return L(name)
            except Exception as e: print(name,'JSON tronqué (délai)',flush=True); os.remove(f); return None
        else:
            m=re.search(r'(?i)^retry-after: *(\d+)',open(R+'.hdr').read(),re.M)
            print(name,r.stdout,'retry-after',m and m[1],flush=True); time.sleep(int(m[1])+2 if m else 15*(i+1))
        if os.path.exists(f): os.remove(f)
    print('ÉCHEC',name,flush=True); return None
def L(n): return [{k:v['value'] for k,v in b.items()} for b in json.load(open(R+n+'.json'))['results']['bindings']]
def qid(u): return u.split('/')[-1]
def batch(name,ids,tmpl,size=350):
    out=[]; ids=sorted(set(ids),key=lambda x:int(x[1:]))
    import hashlib
    for k in range(0,len(ids),size):
        part=ids[k:k+size]
        h=hashlib.md5((tmpl+' '.join(part)).encode()).hexdigest()[:8]
        r=sq('%s_%s'%(name,h),tmpl.replace('IDS',' '.join('wd:'+i for i in part)))
        if r is None and size>40: return batch(name,ids,tmpl,size//2)
        out+=r or []
    return out
def sub(name,root): return [qid(r['t']) for r in sq('sub_'+name,'SELECT ?t WHERE { ?t wdt:P279* wd:%s }'%root)]

INFO='''SELECT ?i ?s (SAMPLE(?fr) AS ?f) (SAMPLE(?mul) AS ?m) (SAMPLE(?en) AS ?e) (SAMPLE(?fw) AS ?w) (GROUP_CONCAT(DISTINCT ?iso;separator=" ") AS ?cs) (GROUP_CONCAT(DISTINCT ?t;separator=" ") AS ?ts) (MAX(?p) AS ?pop) (SAMPLE(?co) AS ?coord) WHERE { VALUES ?i {IDS} ?i wikibase:sitelinks ?s.
 OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?i rdfs:label ?mul FILTER(lang(?mul)="mul")} OPTIONAL{?i rdfs:label ?en FILTER(lang(?en)="en")}
 OPTIONAL{?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?fw}
 OPTIONAL{?i wdt:P17 ?c. ?c wdt:P297 ?iso} OPTIONAL{?i wdt:P31 ?t} OPTIONAL{?i wdt:P1082 ?p} OPTIONAL{?i wdt:P625 ?co} } GROUP BY ?i ?s'''
ALT='SELECT ?i ?a WHERE { VALUES ?i {IDS} ?i skos:altLabel ?a FILTER(lang(?a)="fr") }'

if __name__=='__main__':
    # ---------- villes ----------
    pop=[qid(r['i']) for r in sq('popids','SELECT DISTINCT ?i WHERE { ?i wdt:P1082 ?p FILTER(?p>=250000) ?i wikibase:sitelinks ?s FILTER(?s>=12) }')]
    settle=set(sub('settle','Q486972'))|set(sub('city','Q515'))
    pinfo=batch('pinfo',pop,INFO)
    types=sorted({qid(t) for r in pinfo for t in r.get('ts','').split() if qid(t) in settle},key=lambda x:int(x[1:]))
    # très connues : parmi tout ce qui a >= 70 wikipédias et des coordonnées, le tri par type se fait ensuite
    ftypes=[t for t,n in json.load(open('/tmp/w/build/dico_geo_types.json'))]+['Q3957','Q532','Q15284','Q747074','Q262166','Q2039348','Q42744322','Q1134686','Q3184121','Q70208','Q667509','Q116457956','Q2989457','Q1500350','Q1750636','Q5084','Q23925393','Q133442','Q1048835','Q5327369','Q1070990','Q493522','Q15063611','Q1115575','Q3327873','Q755707','Q14757767','Q3558430','Q1852859','Q7930989','Q2590631','Q640364','Q659103','Q16858213','Q34442','Q17343829','Q498162','Q1906268','Q22865','Q85482556','Q134626','Q5119']
    ftypes=sorted(set(ftypes))
    famous=[qid(r['i']) for r in batch('fam',ftypes,'SELECT DISTINCT ?i WHERE { VALUES ?t {IDS} ?i wdt:P31 ?t; wikibase:sitelinks ?s FILTER(?s>=70) }',60)]
    frc=[qid(r['i']) for r in sq('frcom','SELECT DISTINCT ?i WHERE { ?i wdt:P374 ?code; wdt:P1082 ?p FILTER(?p>=20000) }')]
    arr=[qid(r['c']) for r in sq('arrond','SELECT DISTINCT ?c WHERE { ?a wdt:P31 wd:Q194203; wdt:P36 ?c }')]
    pref=sq('prefs','SELECT ?code ?c WHERE { ?d wdt:P2586 ?code; wdt:P36 ?c. FILTER NOT EXISTS{?d wdt:P576 ?x} }')
    TOUR='''Saint-Tropez|Deauville|Honfleur|Étretat|Chamonix-Mont-Blanc|Megève|Courchevel|Val-d'Isère|Tignes|Les Deux Alpes|Font-Romeu-Odeillo-Via|La Bourboule|Le Mont-Dore|Carnac|Quiberon|Concarneau|Dinard|Saint-Malo|Perros-Guirec|La Baule-Escoublac|Pornic|Les Sables-d'Olonne|Royan|Arcachon|Biarritz|Saint-Jean-de-Luz|Hendaye|Collioure|Argelès-sur-Mer|Le Grau-du-Roi|La Grande-Motte|Palavas-les-Flots|Cassis|Bandol|Sanary-sur-Mer|Hyères|Le Lavandou|Sainte-Maxime|Fréjus|Saint-Raphaël (Var)|Cannes|Antibes|Menton|Grasse|Vence|Saint-Paul-de-Vence|Èze|Gordes|Roussillon (Vaucluse)|Les Baux-de-Provence|Saint-Rémy-de-Provence|Orange (Vaucluse)|Vaison-la-Romaine|Rocamadour|Sarlat-la-Canéda|Saint-Cirq-Lapopie|Conques-en-Rouergue|Cordes-sur-Ciel|Carcassonne|Aigues-Mortes|Uzès|Millau|Lourdes|Cauterets|Annecy|Évian-les-Bains|Thonon-les-Bains|Aix-les-Bains|Vichy|Vittel|Contrexéville|Plombières-les-Bains|Gérardmer|Colmar|Riquewihr|Eguisheim|Kaysersberg|Obernai|Beaune|Vézelay|Cluny|Paray-le-Monial|Chablis|Épernay|Saint-Émilion|Cognac|La Rochelle|Rochefort (Charente-Maritime)|Chinon|Amboise|Chambord (Loir-et-Cher)|Chenonceaux|Azay-le-Rideau|Saumur|Giverny|Fontainebleau|Chantilly|Senlis|Provins|Versailles|Saint-Germain-en-Laye|Le Touquet-Paris-Plage|Cabourg|Trouville-sur-Mer|Bayeux|Arromanches-les-Bains|Sainte-Mère-Église|Le Mont-Saint-Michel|Cancale|Roscoff|Locronan|Pont-Aven|Guérande|Noirmoutier-en-l'Île|Porto-Vecchio|Bonifacio|Calvi|Saint-Florent (Haute-Corse)|Propriano|Saint-Gilles-les-Bains|Sainte-Anne (Martinique)|Lascaux|Montignac-Lascaux|Domrémy-la-Pucelle|Colombey-les-Deux-Églises|Illiers-Combray|Auvers-sur-Oise|Barbizon|Yvoire|La Clusaz|Les Gets|Morzine|La Plagne|Les Arcs|Méribel|Alpe d'Huez|Serre Chevalier|Isola 2000|Pralognan-la-Vanoise|Bruges|Venise|Pise|Sienne|Vérone|Côme|Sanremo|Portofino|Amalfi|Positano|Sorrente|Pompéi|Assise|San Gimignano|Cortina d'Ampezzo|Saint-Moritz|Zermatt|Gstaad|Davos|Interlaken|Lucerne|Montreux|Lausanne|Locarno|Lugano|Crans-Montana|Verbier|Innsbruck|Salzbourg|Kitzbühel|Garmisch-Partenkirchen|Heidelberg|Rothenburg ob der Tauber|Füssen|Baden-Baden|Spa|Knokke-Heist|Ostende|Dinant|Waterloo|Durbuy|Bastogne|Oxford|Cambridge|York|Bath|Brighton|Stratford-upon-Avon|Windsor (Angleterre)|Canterbury|Douvres|Inverness|Galway|Cork|Saint-Sébastien|Grenade (Espagne)|Cordoue|Tolède|Ségovie|Salamanque|Saint-Jacques-de-Compostelle|Benidorm|Marbella|Torremolinos|Salou|Lloret de Mar|Rosas|Cadaqués|Figueras|Ibiza (ville)|Albufeira|Lagos (Portugal)|Faro|Sintra|Fátima|Nazaré|Coimbra|Santorin|Olympie|Delphes|Corinthe|Sparte|Héraklion|Rhodes (ville)|Dubrovnik|Split|Mostar|Kotor|Bled|Český Krumlov|Karlovy Vary|Cracovie|Zakopane|Auschwitz|Oświęcim|Brașov|Antalya|Bodrum|Éphèse|Marrakech|Essaouira|Agadir|Chefchaouen|Djerba|Hammamet|Sousse|Monastir|Louxor|Assouan|Charm el-Cheikh|Hurghada|Alexandrie|Pétra|Eilat|Bethléem|Nazareth|Tombouctou|Zanzibar (ville)|Victoria Falls|Cancún|Acapulco|Playa del Carmen|Puerto Vallarta|Varadero|Trinidad (Cuba)|Punta Cana|Cuzco|Machu Picchu|Ushuaïa|Valparaíso|Punta del Este|Aspen|Las Vegas|Miami|Orlando|Key West|Malibu|Santa Monica|Salem (Massachusetts)|Woodstock (New York)|Niagara Falls (Ontario)|Whistler|Banff|Bombay|Agra|Jaipur|Bénarès|Goa|Kyoto|Nara|Hiroshima|Phuket|Pattaya|Chiang Mai|Siem Reap|Hội An|Luang Prabang|Ubud|Lhassa|Samarcande|Boukhara|Persépolis|Palmyre|Babylone|Nice|Lake Placid|Lillehammer|Albertville|PyeongChang|Sotchi|Nagano|Salt Lake City|Saint-Louis (Missouri)|Anvers|Squaw Valley|Davos|Cherbourg-en-Cotentin|Évry-Courcouronnes|Saint-Denis (Seine-Saint-Denis)'''.split('|')
    tour=sq('tour','SELECT ?t ?i WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://fr.wikipedia.org/>; schema:name ?t }'%' '.join(json.dumps(t,ensure_ascii=False)+'@fr' for t in sorted(set(TOUR))))
    cur=json.load(open('/tmp/w/src/vil/deck.json'))['items']; capq=json.load(open('/tmp/w/build/data/fusgeo/capq.json'))
    ne=[f['properties'] for f in json.load(open('/tmp/w/src/vil/ne.geojson'))['features']]
    others=[qid(r['c']) for r in pref]+arr+[qid(r['i']) for r in tour]+[x['q'] for x in cur]+list(capq.values())+[p['WIKIDATAID'] for p in ne if (p.get('WIKIDATAID') or '').startswith('Q') and (p['POP_MAX']>=280000 or p['ADM0CAP'])]
    batch('cinfo',[i for i in famous+frc+others if i not in set(pop)],INFO)

