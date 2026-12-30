# Fabrique /tmp/w/src/bas/deck.json (NBA). Entrees : panel.txt, bbr/ (git clone --depth 1 https://github.com/sumitrodatta/bball-reference-datasets),
# wd.json et wiki.json (python3 sp_bas_get.py)
import json,re,collections,os
from sp_bas_get import B,D,rows,panel
wd=json.load(open(B+"wd.json")); W=json.load(open(B+"wiki.json")); P=panel()
AU="1er décembre 2026"
def by(f):
    d=collections.defaultdict(list)
    for r in rows(f): d[r["player_id"]].append(r)
    return d
TOT=by("Player Totals.csv"); AS=by("All-Star Selections.csv"); EOS=by("End of Season Teams.csv"); AW=by("Player Award Shares.csv"); DR=by("Draft Pick History.csv")
def num(x):
    try: return float(x)
    except: return None
def seasons(pid):
    d=collections.defaultdict(list)
    for r in TOT[pid]:
        if r["lg"] in ("NBA","BAA"): d[int(r["season"])].append(r)
    out={}
    for s,l in d.items():
        t=[r for r in l if re.match(r"(TOT|\dTM)$",r["team"])]
        out[s]=t[0] if t else l[0]
        assert t or len(l)==1,(pid,s)
    return out
def total(S,col,start=0):
    """somme ; None si la stat n'existait pas pour plus d'un quart de la carriere ou manque"""
    if sum(s<start for s in S)>len(S)/4: return None
    v=[num(r[col]) for s,r in S.items() if s>=start]
    if not v or any(x is None for x in v): return None
    return int(sum(v))
def count(h,pat):
    for l in h.split("\n"):
        if not l.lstrip().startswith("*"): continue
        m=re.search(r"^\W*(?:(\d+)\s*[×x]\s*)?"+pat,re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",l.strip().lstrip("*").strip()))
        if m: return int(m.group(1) or 1)
    return 0
def box(t,k):
    m=re.search(r"\|\s*"+k+r"\s*=[ \t]*([^\n]*)",t); return m.group(1).strip() if m else ""

POS={"M":"Meneur","A":"Arrière","L":"Ailier","F":"Ailier fort","P":"Pivot"}
FR={"Anfernee Hardaway":"Penny Hardaway","Shaquille O'Neal":"Shaquille O’Neal","Amar'e Stoudemire":"Amar’e Stoudemire","De'Aaron Fox":"De’Aaron Fox"}
items=[];checks=[]
for nom,pos,z,k,ci in P:
    pid=ci["player_id"]; w=wd[pid]; t=W[w["t"]]; S=seasons(pid); h=re.sub(r"\|\s*highlights\s*=[ \t]*","\n",t); v={}
    if nom=="Kyrie Irving": z="US"
    def put(c,x):
        if x is not None: v[c]=x
    g=total(S,"g"); pts=total(S,"pts"); reb=total(S,"trb",1951); ast=total(S,"ast")
    put("points",pts); put("ppm",round(pts/g,1)); put("rebonds",reb)
    if reb is not None:
        S2=[r for s,r in S.items() if s>=1951]; put("rpm",round(reb/sum(int(r["g"]) for r in S2),1))
    put("passes",ast); put("apm",round(ast/g,1))
    put("contres",total(S,"blk",1974)); put("interceptions",total(S,"stl",1974))
    put("troispoints",total(S,"x3p",1980))
    a=total(S,"x3pa",1980); m=total(S,"x3p",1980)
    if a is not None and a>=100: v["pct3"]=round(100*m/a,1)
    put("pctlf",round(100*total(S,"ft")/total(S,"fta"),1))
    put("matchs",g); put("saisons",len(S))
    put("titres",count(h,r"(?:BAA/)?NBA champion(?!\w)(?! scor)"))
    put("mvp",count(h,r"NBA Most Valuable Player"))
    put("allstar",len({r["season"] for r in AS[pid] if r["lg"]=="NBA"}))
    put("allnba",sum(count(h,r"All-(?:BAA/NBA|NBA/BAA|NBA|BAA) "+x+" Team") for x in("First","Second","Third")))
    # triple-doubles : colonne verifiee contre la liste Wikipedia ; absente avant 1951 (pas de rebonds)
    put("triples",total(S,"trp_dbl",1951))
    put("taille",round(float(ci["ht_in_in"])*2.54)); put("poids",round(float(ci["wt"])*0.45359237))
    dp=box(t,"draft_pick")   # Wikipedia d'abord : le jeu de donnees compte les choix territoriaux
    if "erritorial" not in dp+box(t,"draft_round"):
        m=re.match(r"\d+",dp)
        if m: v["draft"]=int(m.group())
        elif DR[pid]: v["draft"]=min(int(r["overall_pick"]) for r in DR[pid])
    v["naissance"]=int(ci["birth_date"][:4]); v["celebrite"]=int(w["sl"])
    actif=0 if re.search(r"\d",box(t,"career_end")) else 1
    name=FR.get(nom,nom)
    items.append({"q":w["i"].split("/")[-1],"nom":name,"z":z,"an":v["naissance"],"actif":actif,"k":k,"info":POS[pos],"v":v})
    checks.append((name,v,h,t,pid,S))

def cat(i,e,n,t,g,u,x,asc=0,f="",z=0,src="https://github.com/sumitrodatta/bball-reference-datasets",s="Basketball-Reference",note=""):
    return dict(id=i,e=e,n=n,t=t,g=g,u=u,x=x,s=s,y=AU,src=src,asc=asc,f=f,z=z,note=note)
SR="Saison régulière NBA"
C=[
cat("points","🏀","Points en carrière",SR,"Attaque","points","Le total des points marqués en saison régulière NBA. Les playoffs et l’ancienne ligue ABA ne comptent pas. Le numéro 1 est LeBron James.",f="points"),
cat("ppm","🔥","Points par match",SR,"Attaque","points par match","La moyenne de points par match sur toute la carrière, playoffs non compris. Michael Jordan et Wilt Chamberlain dominent.",f="points"),
cat("rebonds","🧲","Rebonds en carrière",SR,"Jeu intérieur","rebonds","Le nombre de ballons récupérés après un tir manqué, en saison régulière. Le numéro 1 est Wilt Chamberlain.",f="rebonds"),
cat("rpm","🪜","Rebonds par match",SR,"Jeu intérieur","rebonds par match","La moyenne de rebonds par match en saison régulière. Wilt Chamberlain est en tête, devant Bill Russell.",f="rebonds"),
cat("passes","🤝","Passes décisives",SR,"Création","passes","Le total des passes qui amènent directement un panier, en saison régulière. Le numéro 1 est John Stockton.",f="passes"),
cat("apm","🎁","Passes par match",SR,"Création","passes par match","La moyenne de passes décisives par match en saison régulière. Magic Johnson est en tête.",f="passes"),
cat("contres","✋","Contres en carrière",SR,"Défense","contres","Les tirs adverses bloqués. Ils ne sont comptés que depuis 1973 : les anciens joueurs ne sont pas classés. Le numéro 1 est Hakeem Olajuwon.",f="contres"),
cat("interceptions","🕵️","Interceptions",SR,"Défense","interceptions","Les ballons volés à l’adversaire, comptés depuis 1973 seulement. Le numéro 1 est John Stockton.",f="interceptions"),
cat("troispoints","🎯","Paniers à 3 points",SR,"Tir","paniers","Le nombre de tirs réussis de loin, derrière l’arc. La ligne à 3 points existe en NBA depuis 1979. Le numéro 1 est Stephen Curry.",f="trois"),
cat("pct3","📐","Adresse à 3 points",SR+" (100 tirs au moins)","Tir","%","La part des tirs à 3 points réussis. Les joueurs qui en ont tenté moins de 100 ne sont pas classés.",f="trois"),
cat("pctlf","🆓","Adresse aux lancers",SR,"Tir","%","La part des lancers francs réussis, ces tirs sans défenseur accordés après une faute. Stephen Curry est en tête."),
cat("matchs","📅","Matchs joués",SR,"Carrière","matchs","Le nombre de matchs de saison régulière NBA disputés. Les playoffs ne comptent pas.",f="longevite"),
cat("saisons","⏳","Saisons en NBA","Saisons avec au moins un match","Carrière","saisons","Le nombre de saisons où le joueur a disputé au moins un match NBA, saison en cours comprise. LeBron James détient le record.",f="longevite"),
cat("titres","💍","Titres NBA","Bagues de champion","Palmarès","titres","Le nombre de fois champion NBA comme joueur. Bill Russell est numéro 1 avec 11 titres.",z=1,src="https://en.wikipedia.org/wiki/List_of_NBA_champions",s="Wikipédia",f="palmares"),
cat("mvp","🏆","Trophées de MVP","Meilleur joueur de la saison","Palmarès","trophées","Le trophée du meilleur joueur de la saison régulière, donné depuis 1956. Les MVP des finales ne comptent pas. Kareem Abdul-Jabbar en a 6.",z=1,f="palmares"),
cat("allstar","⭐","Sélections All-Star","Match des étoiles","Palmarès","sélections","Le nombre de saisons où le joueur a été choisi pour le match des étoiles. LeBron James détient le record.",z=1,f="selections"),
cat("allnba","🥇","Équipes All-NBA","Équipes types de la saison","Palmarès","sélections","Le nombre de fois où le joueur a été classé dans les meilleures équipes types de la saison. LeBron James est numéro 1.",z=1,f="selections"),
cat("triples","3️⃣","Triple-doubles",SR,"Polyvalence","triple-doubles","Un match avec au moins 10 dans trois statistiques, souvent points, rebonds et passes. Russell Westbrook détient le record.",z=1),
cat("taille","📏","Taille","Taille officielle","Profil","cm","La taille du joueur en centimètres. Le plus grand est premier.",f="gabarit"),
cat("poids","⚖️","Poids","Poids officiel","Profil","kg","Le poids officiel du joueur en kilos. Le plus lourd est premier.",f="gabarit"),
cat("draft","🎟️","Rang à la draft","Le plus petit est premier","Profil","rang","La place à laquelle le joueur a été choisi lors de la draft, la sélection des nouveaux joueurs. Les non-draftés ne sont pas classés.",asc=1),
cat("naissance","🎂","Année de naissance","Le plus récent est premier","Profil","","L’année de naissance du joueur. Le plus jeune est premier."),
cat("celebrite","🌍","Célébrité mondiale","Pages Wikipédia en langues","Notoriété","langues","Le nombre de langues dans lesquelles le joueur a une page Wikipédia. Plus il y en a, plus il est connu dans le monde.",s="Wikidata",src="https://www.wikidata.org"),
]
pre=[{"id":"bas1","n":"Classique","e":"🏀","k":"points rebonds passes titres allstar taille celebrite draft"},
{"id":"bas2","n":"Palmarès","e":"🏆","k":"titres mvp allstar allnba points matchs triples celebrite"},
{"id":"bas3","n":"Attaque","e":"🔥","k":"points ppm passes apm troispoints pct3 pctlf triples"},
{"id":"bas4","n":"Défense et muscles","e":"🧱","k":"rebonds rpm contres interceptions taille poids matchs saisons"}]
json.dump({"items":items,"cats":C,"pre":pre},open(B+"deck.json","w"),ensure_ascii=False,separators=(",",":"))

if __name__=="__main__":
    print(len(items),"joueurs ; k=1:",sum(i["k"] for i in items),"; actifs:",sum(i["actif"] for i in items))
    for c in C:
        l=sorted([(i["v"][c["id"]],i["nom"]) for i in items if c["id"] in i["v"]],reverse=not c["asc"])
        print(c["id"],len(l),"|",l[:7],"| fin",l[-3:])
    # recoupements : jeu de donnees (MVP/All-NBA jusqu'en 2025) et listes de meneurs Wikipedia
    print("--- ecarts jeu de donnees")
    for name,v,h,t,pid,S in checks:
        d=dict(mvp=sum(r["award"]=="nba mvp" and r["winner"]=="TRUE" for r in AW[pid]),
               allnba=len({r["season"] for r in EOS[pid] if r["type"] in("All-NBA","All-BAA")}))
        for c in d:
            if d[c]!=v[c]: print(name,c,"deck",v[c],"donnees",d[c])
        o=count(h,r"NBA All-Star(?! Game)(?!.*MVP)")
        if o and o!=v["allstar"]: print(name,"allstar deck",v["allstar"],"wiki",o)
    if os.path.exists(B+"listes.json"):
        L=json.load(open(B+"listes.json"))
        for c,txt in L.items():
            ok=0;bad=[]
            R=[re.sub(r"\{\{sortname\|([^|}]+)\|([^|}]+)[^}]*\}\}",r"[[\1 \2]]",r) for r in re.split(r"\n\s*\|-",txt)]
            for name,v,h,t,pid,S in checks:
                pat=r"\[\["+re.escape(re.sub(r" \(.*","",wd[pid]["t"]))+r"[^\]]*\]\]"
                row=next((r for r in R if re.search(pat,r) and ("nbay" in r or "||" in r) and "[[File" not in r),None)
                if row is None or c not in v: continue
                row=re.sub(r"\{\{nbay[^}]*\}\}|\{\{#expr[^}]*\}\}|\[\[[^\]]*\]\]","",row)
                nums=[int(x.replace(",","")) for x in re.findall(r"(?<![\d.])(?:\d{1,2},\d{3}|\d+)(?![\d.])",row)]
                if v[c] in nums: ok+=1
                else: bad.append((name,v[c],nums[:6]))
            print("liste",c,"exacts",ok,"ecarts",bad)
    print("titres:",{x[0]:x[1]["titres"] for x in checks if x[1]["titres"]})
    print("sans draft:",[x[0] for x in checks if "draft" not in x[1]])
