# Telechargements (identifiants, Wikidata, wikitext Wikipedia) pour sp_bas.py
import csv,json,time,unicodedata,collections,urllib.request,urllib.parse,os
B="/tmp/w/src/bas/"; D=B+"bbr/Data/"; UA={"User-Agent":"planete-huit-build/1.0"}
def rows(f): return list(csv.DictReader(open(D+f)))
def n(s): return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c)).lower()
def panel():
    I=collections.defaultdict(list)
    for r in rows("Player Career Info.csv"): I[n(r["player"])].append(r)
    out=[]
    for l in open(B+"panel.txt"):
        if l[0]=="#" or not l.strip(): continue
        nom,pos,z,k=l.strip().split("|")
        c=sorted(I[n(nom)],key=lambda r:r["player_id"])
        out.append((nom,pos,z,int(k),c[0]))   # Patrick Ewing pere = premier identifiant
    return out
def get(url,data=None):
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,data,UA),timeout=90))
        except Exception as e: print(e); time.sleep(20*(i+1))
    raise SystemExit("echec")
if __name__=="__main__":
    P=panel(); ids=[p[4]["player_id"] for p in P]
    q='''SELECT ?bbr ?i ?sl ?fr ?en ?t WHERE { VALUES ?bbr {%s} ?i wdt:P2685 ?bbr; wikibase:sitelinks ?sl.
 OPTIONAL{?i rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?i rdfs:label ?en FILTER(lang(?en)="en")}
 OPTIONAL{?a schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?e} BIND(?e AS ?t) }'''
    vals=" ".join('"%s/%s"'%(i[0],i) for i in ids)
    r=get("https://query.wikidata.org/sparql",urllib.parse.urlencode({"query":q%vals,"format":"json"}).encode())
    wd={b["bbr"]["value"][2:]:{k:v["value"] for k,v in b.items()} for b in r["results"]["bindings"]}
    miss=[(p[0],p[4]["player_id"]) for p in P if p[4]["player_id"] not in wd]
    print("sans Wikidata:",miss)
    json.dump(wd,open(B+"wd.json","w"),ensure_ascii=False)
    titles=[w["t"] for w in wd.values() if "t" in w]; W={}
    for i in range(0,len(titles),20):
        cont={}
        todo=titles[i:i+20]
        while True:
            a=dict(action="query",prop="revisions",rvprop="content",rvslots="main",rvsection="0",format="json",formatversion="2",titles="|".join(todo),**cont)
            r=get("https://en.wikipedia.org/w/api.php",urllib.parse.urlencode(a).encode()); time.sleep(3.5)
            for pg in r["query"]["pages"]:
                if "revisions" in pg: W[pg["title"]]=pg["revisions"][0]["slots"]["main"]["content"]
            if "continue" not in r: break
            cont=r["continue"]
    print(len(W),"articles"); json.dump(W,open(B+"wiki.json","w"),ensure_ascii=False)
    L={}
    for c,t in dict(points="scoring",rebonds="rebounding",passes="assists",contres="blocks",interceptions="steals",troispoints="3-point scoring",triples="triple-double",matchs="games played").items():
        a=dict(action="query",prop="revisions",rvprop="content",rvslots="main",format="json",formatversion="2",titles="List of NBA career %s leaders"%t)
        L[c]=get("https://en.wikipedia.org/w/api.php",urllib.parse.urlencode(a).encode())["query"]["pages"][0]["revisions"][0]["slots"]["main"]["content"]; time.sleep(3.5)
    json.dump(L,open(B+"listes.json","w"),ensure_ascii=False)
