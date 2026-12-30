# Élargir le dictionnaire de « La fusée »

Le jeu : une question (« Un fleuve d'Europe »), le joueur (français, grand public, sur téléphone) tape une réponse, l'autocomplétion ne propose QUE les noms du dictionnaire de la classe demandée, et la réponse n'est acceptée que si elle est dans la liste `a` de la question. Plus la réponse est rare parmi `a` (tri par `p`, la notoriété), plus elle rapporte. Plainte du client : « il manque trop de choses dans le répertoire ». But : que toute réponse juste raisonnable soit trouvée ET acceptée.

## Entrée et sortie
- Existant : `/tmp/w/src/fus/{geo,an,sp}.json`, format `{"dict":[{"n","p","al","c"}],"q":[{"t","c","d","a":[indices de dict]}]}`. n = nom français affiché, unique dans sa classe c ; p = nombre de liens interlangues Wikidata ; al = variantes (facultatif) ; c = classe ; t = texte de la question ; d = difficulté 1 à 3 ; a = bonnes réponses.
- Les corrections faites après coup sont dans `/tmp/w/build/fus_out.py` : reprends-les, y compris les questions supprimées (`drop`), que tu ne remets que si tu les recalcules proprement.
- Sortie : `/tmp/w/src/fus/v2/{geo,an,sp}.json`, même format. Script(s) dans `/tmp/w/build/dico_{geo,an,sp}*.py`. N'écris dans aucun autre fichier existant, ne touche ni à git ni à l'appli.
- Taille : JSON final compact de 900 Ko maximum par univers.

## Règles
1. Les listes `a` se RECALCULENT à partir de propriétés (Wikidata ou bases déjà sur le disque), pas de mémoire. Une entrée ajoutée au dictionnaire sans être dans les bonnes listes est pire que rien : elle serait proposée puis refusée. Si une propriété manque pour certaines entrées, complète-la, ou retire l'entrée, ou retire la question.
2. Dans le doute sur une réponse défendable (pays à cheval sur deux continents, joueur passé brièvement au club), l'ACCEPTER.
3. Garde les questions actuelles (texte et classe) quand elles restent bonnes ; tu peux en ajouter et en supprimer. Au moins 6 bonnes réponses par question.
4. Variantes `al` : orthographes courantes, sans tiret, surnom, nom d'usage, nom anglais si répandu, singulier ou féminin, nom court. L'appli ignore déjà accents, majuscules, tirets et apostrophes, et trouve un mot au milieu du nom : inutile de les répéter.
5. Noms français d'usage, avec majuscule initiale. Pas de doublon ni de quasi-doublon dans une classe (« Lyon » et « Lyon (ville) »). Homonymes : précision entre parenthèses.
6. `p` cohérent dans toute la classe : sitelinks de l'entité elle-même. Corrige les valeurs absurdes (Pays-Bas à 108).
7. Test de rappel obligatoire : pour CHAQUE type de question, écris de tête 15 à 30 réponses qu'un Français taperait, des évidentes aux rares, vérifie qu'elles sont dans le dictionnaire et acceptées, corrige, recommence. Vérifie aussi au hasard 5 réponses par question pour les faux positifs.
8. Wikidata : https://query.wikidata.org/sparql en POST, User-Agent `planete-huit-build/1.0 (free educational game)`, une requête à la fois, 3 s entre deux, respecter retry-after ; découper les requêtes qui expirent. Exemple : `/tmp/w/build/wd.py`. Ne mets aucune donnée personnelle dans les requêtes. Les données téléchargées vont dans `/tmp/w/src/fus/v2/raw/<univers>/`.

## Compte rendu attendu (court)
Nombre d'entrées par classe avant et après, nombre de questions, questions ajoutées ou supprimées, résultat du test de rappel, doutes restants.

## Exemples donnés par le client (à tester en premier)
- Sport : Serge Aurier doit être accepté comme joueur de Tottenham (et du PSG, de Toulouse, Lens, Nottingham Forest…). Les questions de club demandent les effectifs complets, passés et présents (au moins depuis 1990), pas seulement les vedettes.
- Animaux : « un animal venimeux » manquait de presque tous les serpents venimeux ; il faut aussi araignées, scorpions, poissons (vive, rascasse, poisson-pierre), méduses, guêpes, etc. Même exigence pour toutes les questions de caractère.
- Géographie : même exigence d'exhaustivité.
