# Format attendu pour un paquet de données (deck) du jeu « Planète huit »
Principe du jeu : un élément (joueur, ville…) arrive, on le range dans une catégorie ; son RANG dans la catégorie = ses points.
Il faut donc, pour ~120 à 160 éléments, environ 15 à 20 catégories chiffrées, bien remplies (viser 80 % ou plus), et qui départagent (peu d'ex æquo).

Fichier JSON à écrire : /tmp/w/src/<dossier>/deck.json
{"items":[{"q":"Q615","nom":"Lionel Messi","z":"AR","an":1987,"actif":1,"k":1,"info":"Attaquant","v":{"buts":850,"taille":170}}],
 "cats":[{"id":"buts","e":"⚽","n":"Buts en carrière","t":"Tous matchs officiels","g":"Attaque","u":"buts","x":"Une ou deux phrases très simples en français : ce qui est mesuré, ce qui ne compte pas, qui est numéro 1.","s":"Wikipédia","y":"décembre 2026","src":"https://…","asc":0,"f":"","z":0,"note":""}],
 "pre":[{"id":"xx1","n":"Classique","e":"🎯","k":"8 identifiants de catégories séparés par des espaces"}]}
- q = identifiant Wikidata (servira pour la photo et les liens). nom = nom français usuel. z = code pays ISO 2 lettres (GB-ENG -> GB). k = 1 si le grand public français le connaît (45 à 60 éléments), sinon 0.
- v : seulement des nombres sourcés. JAMAIS de valeur devinée ou de mémoire : si la source ne la donne pas, on ne met pas la clé. Un vrai zéro (0 titre) est écrit 0.
- cats : asc=1 si le plus petit est premier ; f = famille (deux catégories de même famille ne tombent pas ensemble) ; z=1 si 0 doit valoir « non classé » (100 points). u = unité au pluriel. n court (moins de 26 caractères). Textes en français correct avec apostrophe ’.
- id de catégorie : lettres minuscules, uniques. pre : 3 à 5 grilles thématiques de 8 catégories exactement.
- Garde le script Python qui fabrique le fichier dans /tmp/w/build/ (nom donné dans la consigne), relançable, et les téléchargements dans /tmp/w/src/<dossier>/.
- Contrôle final : affiche pour chaque catégorie le nombre de valeurs, le top 7 et les 3 derniers ; vérifie le bon sens (unités, homonymes, valeurs absurdes) et recoupe au moins 15 valeurs connues avec une seconde source.
Réseau : autorisés seulement en.wikipedia.org, query.wikidata.org, commons.wikimedia.org, github.com / raw.githubusercontent.com, pypi. Tout autre site est bloqué, n'insiste pas. Avec curl, User-Agent « planete-huit-build/1.0 ». Wikipédia limite le débit : 3 s minimum entre deux requêtes, 1 seule à la fois, préfère l'API avec titres groupés (action=query / action=parse&prop=wikitext). Wikidata : requêtes POST avec VALUES (≤ 400 éléments), 1 s entre deux.
Ne touche à rien d'autre que ton dossier et ton script. Ne publie rien, n'envoie aucun message, pas de sous-agent.
