# Selenia City : préparation ciblée

Sources officielles : [jeu public](https://www.codingame.com/multiplayer/optimization/selenia-city), [énoncé français](https://github.com/CodinGame/FallChallenge2024-SeleniaCity/blob/main/config/statement_fr.html), [moteur](https://github.com/CodinGame/FallChallenge2024-SeleniaCity). Lire la version jouée intégralement ; l'identité des cartes ODC avec celles du jeu public n'est pas établie.

## Particularités à vérifier dans le moteur

Le jeu public dure 20 mois de 20 jours. L'état des bâtiments persiste ; le flux fournit seulement les nouveaux bâtiments. Les routes et capsules reçues décrivent ce qui existe réellement, y compris après des commandes refusées.

Les tubes sont bidirectionnels, les téléporteurs orientés. Les voyageurs utilisent des distances topologiques, pas la longueur géométrique ni un horaire optimal. Les priorités de capsules et de voyageurs influencent le score : reproduire leur ordre exact, la capacité des tubes et les phases d'une journée avant d'évaluer un plan.

Vérifier aussi : remise à zéro mensuelle, arrondis des coûts et intérêts, budget, croisement des tubes, limite de degré, téléporteurs, identifiants et boucles des capsules. L'infrastructure est irréversible ; comparer livraison immédiate, réutilisation future et blocages géométriques.

## Construire une référence puis mesurer

Commencer par une référence faisable : liaisons directes vers des modules demandés, capsules aller-retour, ordre de priorité stable. Ne créer un tube qu'en réservant aussi le coût de sa capsule. Conserver WAIT comme action sûre si aucune construction n'est rentable ou faisable.

Évaluer ensuite les téléporteurs, la mutualisation, l'équilibrage entre modules, les capacités et le report des dépenses. Utiliser [score-optimization.md](score-optimization.md), [geometry.md](geometry.md) et [simulation.md](simulation.md). Choisir les améliorations d'après les scores du referee, pas d'après les seules distances ou le nombre de constructions.

Le banc inclus dans `assets/selenia/` prépare le moteur officiel séparément et compare des agents sur les mêmes cas. Depuis ce dossier, lancer `python bench.py --prepare` avec Git, JDK 17+ et Maven disponibles ; voir son README pour les chemins explicites et l'ajout de bots. Le workspace de préparation possède aussi une copie dans `contest-kit/selenia/`. Les cartes publiques ne sont pas les validateurs cachés du concours.
