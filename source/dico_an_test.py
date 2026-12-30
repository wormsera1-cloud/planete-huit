import json,unicodedata,sys,random
d=json.load(open('/tmp/w/src/fus/v2/an.json'));D,Q=d['dict'],d['q']
def norm(s): return ' '.join(''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe')) if not unicodedata.combining(c)).replace('-',' ').replace("'",' ').replace('’',' ').split())
def find(w,classes):
    k=norm(w);r=[i for i,x in enumerate(D) if x['c'] in classes and k in [norm(n) for n in [x['n']]+x.get('al',[])]]
    return r
tot=miss=0;out=[]
def test(t,words):
    global tot,miss
    q=next((q for q in Q if q['t'].startswith(t)),None)
    if not q: print('PAS DE QUESTION',t);return
    cl={D[i]['c'] for i in q['a']}|{q['c']}
    nf=[];ref=[]
    for w in words.split(';'):
        tot+=1;r=find(w,cl)
        if not r: nf.append(w);miss+=1
        elif not set(r)&set(q['a']): ref.append(w);miss+=1
    if nf or ref: print('##',q['t'],'| absents:',nf,'| refusés:',ref)
T={
'Un mammifère sauvage qui vit en France':'renard;cerf;chevreuil;sanglier;lapin;lièvre;écureuil;hérisson;loup;ours brun;lynx;blaireau;belette;hermine;fouine;martre;putois;loutre;castor;ragondin;marmotte;chamois;bouquetin;mouflon;daim;taupe;musaraigne;chauve-souris;pipistrelle;loir;lérot;muscardin;mulot;campagnol;rat;souris;dauphin;baleine;cachalot;orque;phoque;genette;chat sauvage;vison;desman des Pyrénées;isard;raton laveur;rorqual',
'Un mammifère qui vit en Europe':'vache;cochon;cheval;mouton;chèvre;chien;chat;renne;élan;bison;glouton;renard polaire;ours;loup;cerf;écureuil;porc-épic;chacal;hamster;lemming;morse;phoque moine;castor;mouflon;saïga;macaque berbère;furet',
'Un mammifère qui vit en Afrique':'lion;éléphant;girafe;zèbre;hippopotame;rhinocéros;gazelle;antilope;gnou;guépard;léopard;hyène;singe;gorille;chimpanzé;babouin;lémurien;okapi;phacochère;suricate;fennec;buffle;dromadaire;chacal;mangouste;oryctérope;impala;koudou;mandrill;panthère;porc-épic;pangolin;lycaon;serval;caracal;chauve-souris',
'Un mammifère qui vit en Asie':'tigre;panda;éléphant;orang-outan;gibbon;macaque;singe;panda roux;rhinocéros;chameau;yack;ours;léopard;panthère des neiges;buffle;cerf;pangolin;tapir;binturong;dhole;lion;loup;gazelle;antilope;mangouste;gaur;saola;écureuil',
'Un mammifère qui vit en Amérique du Nord':'bison;ours noir;grizzli;caribou;orignal;coyote;loup;puma;lynx;raton laveur;mouffette;castor;opossum;écureuil;chien de prairie;bœuf musqué;pronghorn;tatou;jaguar;singe;paresseux;glouton;ours blanc;cerf;lamantin;porc-épic;vison;rat musqué',
'Un mammifère qui vit en Amérique du Sud':'jaguar;puma;lama;alpaga;vigogne;paresseux;tamanoir;tatou;capybara;tapir;ocelot;singe;ouistiti;tamarin;cobaye;chinchilla;pécari;loup à crinière;kinkajou;coati;dauphin;loutre géante;cerf;ours à lunettes;opossum',
'Un mammifère qui vit en Océanie':'kangourou;koala;wombat;wallaby;ornithorynque;échidné;diable de tasmanie;dingo;quokka;phalanger;dromadaire;lapin;chauve-souris;dugong;renard;cheval;cochon;mouton;thylacine',
'Un mammifère qui vit dans la mer':'baleine;dauphin;orque;cachalot;phoque;otarie;morse;narval;béluga;marsouin;lamantin;dugong;ours blanc;loutre de mer;baleine bleue;rorqual;éléphant de mer;lion de mer',
'Un félin':'lion;tigre;léopard;guépard;jaguar;puma;lynx;chat;panthère;ocelot;serval;caracal;panthère des neiges;chat sauvage;margay;cougar;panthère noire',
'Un membre de la famille du chien':'chien;loup;renard;coyote;chacal;lycaon;fennec;dingo;dhole;renard polaire;tanuki;loup à crinière',
'Un primate':'singe;gorille;chimpanzé;orang-outan;bonobo;babouin;macaque;mandrill;gibbon;ouistiti;tamarin;lémurien;maki catta;aye-aye;capucin;saïmiri;homme;nasique;singe araignée;galago',
'Un singe':'gorille;chimpanzé;orang-outan;bonobo;babouin;macaque;mandrill;gibbon;ouistiti;capucin;magot;singe hurleur;nasique;atèle',
'Un rongeur':'souris;rat;écureuil;castor;hamster;cochon d\'inde;porc-épic;marmotte;capybara;ragondin;chinchilla;loir;mulot;campagnol;gerbille;lemming;rat musqué;chien de prairie;tamia;lérot;octodon',
'Un cétacé':'baleine;dauphin;orque;cachalot;narval;béluga;marsouin;rorqual;baleine bleue;baleine à bosse;globicéphale;dauphin de risso',
'Un membre de la famille du cerf':'cerf;chevreuil;daim;renne;élan;caribou;orignal;wapiti;muntjac;cerf sika;biche;cerf de virginie',
'Une antilope ou une gazelle':'antilope;gazelle;gnou;impala;springbok;oryx;koudou;bongo;saïga;nyala;addax;bubale;éland;dik-dik',
'Un marsupial':'kangourou;koala;wombat;wallaby;diable de tasmanie;opossum;quokka;phalanger;dendrolague;sarigue',
'Un mammifère à sabots':'vache;cheval;cochon;mouton;chèvre;âne;sanglier;cerf;girafe;zèbre;rhinocéros;hippopotame;chameau;lama;bison;buffle;antilope;tapir;okapi;yak;renne;mouflon;bouquetin;poney',
'Un mammifère qui porte des cornes':'vache;chèvre;mouton;bison;buffle;rhinocéros;girafe;cerf;renne;élan;antilope;gazelle;bouquetin;mouflon;yak;chevreuil;taureau;bélier',
'Un mammifère domestiqué':'chien;chat;cheval;vache;mouton;chèvre;cochon;âne;lapin;hamster;cochon d\'inde;dromadaire;chameau;lama;alpaga;furet;renne;yak;buffle;poney;mulet;zébu;éléphant',
'Un mammifère menacé':'panda;tigre;éléphant;rhinocéros;gorille;orang-outan;chimpanzé;baleine bleue;lion;guépard;hippopotame;ours blanc;girafe;panda roux;koala;lémurien;maki catta;lynx pardelle;bonobo;lycaon;tapir;dugong',
'Un oiseau qu’on peut voir à l’état sauvage en France':'moineau;pigeon;pie;corbeau;corneille;merle;rouge-gorge;mésange;hirondelle;mouette;goéland;canard;cygne;héron;cigogne;aigle;buse;faucon;milan;vautour;chouette;hibou;coucou;pic;pinson;chardonneret;rossignol;alouette;étourneau;geai;pigeon ramier;tourterelle;faisan;perdrix;caille;flamant rose;cormoran;martin-pêcheur;huppe;guêpier;loriot;martinet;grue;oie;colvert;foulque;poule d\'eau;macareux;fou de bassan;gypaète;balbuzard;grand-duc;vanneau;bécasse;sterne;pingouin;perruche à collier',
'Un oiseau qui vit en Europe':'poule;coq;moineau;pie;aigle;cygne;pélican;flamant;cigogne;harfang;macareux;pingouin;canard;oie;dinde;paon;perroquet',
'Un oiseau qui vit en Afrique':'autruche;flamant rose;pélican;perroquet;vautour;calao;touraco;marabout;ibis;pintade;messager sagittaire;hirondelle;cigogne;manchot;tisserin;inséparable;héron;aigle;rollier;guêpier;grue couronnée;bec-en-sabot;coucou',
'Un oiseau qui vit en Asie':'paon;calao;faisan;perruche;grue du japon;mainate;canard mandarin;coq;aigle;moineau;cacatoès;martin-pêcheur;tragopan;bulbul;hibou;cigogne;pélican;flamant',
'Un oiseau qui vit en Amérique du Nord':'pygargue à tête blanche;aigle;dindon;cardinal;geai bleu;colibri;bernache;condor;urubu;pélican;moqueur;quetzal;ara;toucan;mouette;hibou;roadrunner;flamant',
'Un oiseau qui vit en Amérique du Sud':'toucan;ara;colibri;condor;perroquet;amazone;nandou;flamant;hoazin;quetzal;harpie;manchot;pélican;ibis rouge;toucan toco;vautour;coq de roche',
'Un oiseau qui vit en Océanie':'émeu;kiwi;casoar;cacatoès;perruche;kookaburra;kéa;kakapo;lyre;paradisier;cygne noir;manchot;perroquet;loriquet;calopsitte;albatros;pigeon;cormoran;mouette;pélican',
'Un oiseau de mer':'mouette;goéland;albatros;fou de bassan;cormoran;macareux;pingouin;manchot;sterne;pétrel;puffin;frégate;pélican;guillemot;eider;labbe',
'Un rapace (de jour':'aigle;buse;faucon;épervier;milan;vautour;condor;chouette;hibou;busard;pygargue;harpie;gypaète;balbuzard;crécerelle;effraie;hulotte;grand-duc;secrétaire',
'Une chouette':'chouette;hibou;effraie;hulotte;grand-duc;harfang des neiges;chevêche;petit-duc;chouette lapone;moyen-duc',
'Un perroquet':'perroquet;perruche;cacatoès;ara;perruche ondulée;calopsitte;inséparable;kakapo;kéa;amazone;gris du gabon;loriquet;conure;youyou',
'Un oiseau de la famille des canards':'canard;oie;cygne;colvert;sarcelle;eider;bernache;tadorne;fuligule;harle;canard mandarin;macreuse;souchet;ouette',
'Un échassier':'héron;cigogne;flamant;grue;ibis;spatule;aigrette;marabout;courlis;avocette;échasse;bécasse;bécassine;chevalier;butor;jabiru;tantale',
'Un petit oiseau chanteur':'moineau;merle;rouge-gorge;mésange;pinson;rossignol;chardonneret;canari;hirondelle;fauvette;grive;alouette;bouvreuil;verdier;troglodyte;roitelet;bergeronnette;étourneau;sittelle;linotte',
'Un oiseau qui ne vole pas':'autruche;émeu;manchot;pingouin;kiwi;casoar;nandou;kakapo;dodo',
'Un oiseau de basse-cour':'poule;coq;dinde;dindon;pintade;paon;faisan;perdrix;caille;tétras;lagopède',
'Un oiseau qu’on élève':'poule;coq;canard;oie;dinde;pigeon;pintade;caille;paon;faisan;canari;perroquet;perruche;calopsitte;inséparable;autruche;cygne;diamant mandarin;mainate;émeu',
'Un oiseau menacé':'kakapo;condor de californie;kiwi;ara hyacinthe;grue blanche;albatros;manchot du cap;harpie',
'Un serpent':'vipère;couleuvre;cobra;python;boa;anaconda;mamba;crotale;serpent à sonnette;serpent corail;aspic;naja;serpent des blés;taïpan;serpent marin',
'Un serpent venimeux':'vipère;cobra;mamba;crotale;taïpan;serpent marin;aspic;cobra royal;mamba noir',
'Un lézard':'lézard;gecko;iguane;varan;caméléon;dragon de komodo;orvet;margouillat;pogona;basilic;lézard vert;moloch;tarente',
'Une tortue':'tortue;tortue luth;tortue verte;caouanne;tortue d\'hermann;tortue de floride;tortue des galapagos;tortue marine',
'Un crocodile':'crocodile;alligator;caïman;gavial;crocodile du nil',
'Un reptile qu’on trouve en France':'vipère;couleuvre;orvet;lézard;lézard des murailles;lézard vert;tarente;tortue d\'hermann;tortue de floride;aspic;tortue luth;gecko',
'Un reptile qui vit en Australie' if False else 'Un reptile qui vit en Océanie':'crocodile marin;serpent-tigre;taïpan;moloch;lézard à collerette;python;tortue verte;pogona;varan',
'Un requin':'requin;requin blanc;requin marteau;requin tigre;requin baleine;requin bouledogue;requin bleu;roussette;requin pèlerin;requin taupe;requin mako;requin citron;requin nourrice',
'Un poisson de mer':'thon;sardine;saumon;cabillaud;morue;merlu;colin;sole;bar;dorade;maquereau;anchois;hareng;espadon;requin;raie;hippocampe;poisson-clown;murène;mérou;lotte;turbot;merlan;rouget;poisson lune;barracuda;anguille',
'Un poisson d’eau douce':'truite;saumon;brochet;carpe;perche;sandre;silure;poisson rouge;gardon;tanche;goujon;piranha;anguille;esturgeon;brème;poisson-chat;guppy;ablette;tilapia',
'Un poisson qu’on trouve en France':'truite;brochet;carpe;perche;sardine;anchois;maquereau;bar;dorade;sole;thon;silure;goujon;requin;raie;hippocampe;anguille;saumon;mulet;congre',
'Un poisson qu’on mange':'saumon;thon;cabillaud;sardine;truite;sole;bar;daurade;maquereau;colin;lieu;merlan;panga;tilapia;raie;lotte;rouget;hareng;anchois;carpe;brochet;sandre',
'Un poisson d’aquarium':'poisson rouge;guppy;néon;scalaire;combattant;discus;poisson-clown;molly;platy;corydoras;carpe koï;piranha;poisson-zèbre',
'Un amphibien':'grenouille;crapaud;salamandre;triton;axolotl;rainette;dendrobate',
'Une grenouille':'grenouille;crapaud;rainette;grenouille verte;crapaud buffle;grenouille taureau;xénope',
'Un insecte':'mouche;moustique;abeille;guêpe;frelon;fourmi;papillon;coccinelle;libellule;sauterelle;criquet;grillon;cigale;scarabée;hanneton;puce;pou;punaise;cafard;blatte;mante religieuse;termite;phasme;bourdon;taon;mite;doryphore;gendarme;perce-oreille;luciole;puceron;chenille;lucane',
'Un papillon':'papillon;monarque;machaon;vulcain;paon du jour;piéride;citron;morpho;sphinx;bombyx;mite;chenille',
'Une petite bête (insecte':'araignée;mouche;ver de terre;scorpion;tique;mille-pattes;scolopendre;cloporte;sangsue;escargot' if False else 'araignée;mouche;ver de terre;scorpion;tique;mille-pattes;scolopendre;cloporte;sangsue',
'Une araignée':'araignée;mygale;tarentule;veuve noire;épeire;scorpion;tique;acarien;tégénaire;faucheux',
'Un crustacé':'crabe;crevette;homard;langouste;langoustine;écrevisse;tourteau;krill;bernard l\'ermite;cloporte' ,
'Un mollusque':'escargot;limace;pieuvre;poulpe;calmar;seiche;moule;huître;coquille saint-jacques;bulot;bigorneau;palourde;coque;encornet',
'Un fruit de mer':'moule;huître;crevette;crabe;homard;langoustine;bulot;bigorneau;coquille saint-jacques;palourde;tourteau;oursin;gambas;langouste;couteau;praire;pétoncle',
'Un animal qui vit dans la mer':'requin;baleine;dauphin;pieuvre;méduse;étoile de mer;crabe;tortue marine;phoque;thon;hippocampe;corail;oursin;éponge',
'Un animal venimeux':'serpent;vipère;cobra;araignée;scorpion;guêpe;abeille;frelon;méduse;pieuvre à anneaux bleus;rascasse;vive;poisson-pierre;ornithorynque;crapaud;mygale;veuve noire',
'Un animal qui vole sans':'chauve-souris;mouche;abeille;papillon;libellule;moustique;coccinelle;guêpe;écureuil volant' if False else 'chauve-souris;mouche;abeille;papillon;libellule;moustique;coccinelle;guêpe',
}
for t,w in T.items(): test(t,w)
print('rappel',tot-miss,'/',tot)
if 'voir' in sys.argv:
    random.seed(int(sys.argv[2]))
    for q in Q: print('#',q['t'],len(q['a']),':',';'.join(D[i]['n'] for i in random.sample(q['a'],5)))
