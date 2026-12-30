# Jeu « La fusée » (équivalent de Krillion, à l'envers) : contenu à préparer
Chaque jour, 7 consignes (« Donne-moi un oiseau qui vit en France »). Le joueur tape UNE réponse en 25 s, avec une aide à la frappe qui propose les noms du dictionnaire entier (pas seulement les bonnes réponses). Une bonne réponse rare fait monter la fusée très haut, une réponse évidente un peu, une mauvaise réponse pas du tout. La rareté est calculée à partir de « p » (célébrité) parmi les bonnes réponses de la consigne.
Fichier JSON : /tmp/w/src/fus/<geo|an|sp>.json
{"dict":[{"n":"Mésange bleue","p":79,"al":["mesange"],"c":"oiseau"}],
 "q":[{"t":"Un oiseau qui vit en France","c":"oiseau","d":1,"a":[0,5,12]}]}
- dict : n = nom français usuel, p = nombre de Wikipédias (wikibase:sitelinks), al = autres façons de l'écrire (facultatif, courts), c = type (pays, ville, fleuve, joueur…).
- q : t = consigne commençant par Un/Une, claire, sans ambiguïté, vérifiable, que le grand public comprend ; c = type attendu ; d = 1 facile, 2 moyen, 3 difficile ; a = indices de TOUTES les réponses justes du dictionnaire (l'oubli d'une bonne réponse est la pire erreur : le joueur serait lésé). Entre 6 et ~60 % du dictionnaire du type.
- Les réponses viennent de données calculables (nos fichiers, Wikidata, listes Wikipédia), pas de mémoire. Si une propriété n'est pas sûre pour tous les éléments du dictionnaire, n'en fais pas une consigne.
- Varie : pas plus de 15 % de consignes sur le même modèle (lettres, frontières…).
Réseau : seulement en.wikipedia.org, query.wikidata.org, github/raw.githubusercontent.com. User-Agent « planete-huit-build/1.0 ». Wikipédia : 3 s entre requêtes, une à la fois. Wikidata en POST (≤ 400 VALUES, 1 s entre deux) ; aide : /tmp/w/build/wd.py (fonction q(sparql, fichier)). Ne touche pas aux autres dossiers, ne publie rien, pas de sous-agent. Garde ton script relançable.
