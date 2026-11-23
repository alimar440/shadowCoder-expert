# Raisonnement pour problèmes Hard / Very Hard

Charger ce module lorsque l'idée algorithmique manque, qu'une preuve échoue, que la bonne modélisation est incertaine ou qu'une première méthode dépasse les bornes. Pour un problème déjà reconnu, conserver le processus court du skill. L'objectif est une solution exacte compatible avec les contraintes ; ne pas remplacer silencieusement l'exact par une heuristique.

## Débloquer la modélisation

Formuler les décisions, la faisabilité et l'objectif séparément. Un récit compliqué peut cacher une simple relation de précédence, un conflit, une couverture ou un état augmenté. Préciser les quantificateurs : choisir une solution, toutes les compter, ou répondre à plusieurs requêtes ne demande pas le même algorithme.

Construire une méthode exacte de référence sur petites instances, même exponentielle. Elle doit exprimer directement la définition (énumération, simulation exhaustive), sans reprendre la même réduction ni le même état que la solution optimisée. Utiliser ses résultats pour distinguer les hypothèses, pas pour deviner un motif sans preuve.

Chercher le paramètre réellement petit : nombre d'objets distincts, largeur d'un état, budget, nombre de terminaux, alphabet, taille d'un séparateur. Compter les états et transitions avant de proposer bitmask DP ou meet-in-the-middle. Réduire les parties indépendantes seulement après avoir vérifié qu'aucune contrainte globale (budget partagé, nombre de choix, objectif max/min) ne les recouple.

## Passer de l'intuition à une obligation vérifiable

| Piste | Ce qu'il faut établir | Réfutation ciblée |
|---|---|---|
| Fusion d'états DP | Tout futur utile dépend uniquement de l'état retenu ; base et ordre des dépendances valides | Deux historiques avec même état compressé mais futurs ou coûts différents |
| Dominance | L'état conservé peut réaliser chaque continuation pertinente de l'état supprimé, avec valeur au moins aussi bonne | Ressource omise, objectif secondaire ou obligation future inversant l'ordre |
| Greedy | Échange qui préserve faisabilité et valeur optimale, ou propriété de coupe adaptée | Petites combinaisons où le choix immédiat bloque plusieurs gains futurs |
| Recherche binaire | Prédicat faisable monotone dans le sens annoncé, bornes et sentinelles explicites | Trouver une inversion vrai/faux, aucun faisable, tous faisables |
| Réduction | Transformations dans les deux sens, conservation de l'objectif et bornes sur la taille construite | Solution du problème transformé impossible à reconvertir ; décalage de coût omis |
| Optimisation DP | Hypothèse requise par l'optimisation : monotonie des optima, Monge, ordre des pentes, etc. | Générer une récurrence où cette hypothèse échoue ; vérifier les égalités |

Exprimer dans la réponse le modèle, l'invariant et l'argument de correction utiles. Ne pas remplacer une preuve par le nom d'un algorithme, une intuition de symétrie, des exemples réussis ou une longue narration de recherche.

## Reconnaître une réduction utile

- **Conflits entre choix** : graphe de conflits ; ensemble indépendant ou couverture de sommets. En biparti, exploiter couplage/coupe selon les poids ; le cas général est différent. Ne pas déduire « biparti » du seul fait que deux catégories sont mentionnées : tester/prouver toutes les arêtes.
- **Affectations et capacités** : couplage, flot, scission de sommets. Vérifier intégralité, conservation, bornes et conversion de chaque unité de flot en décision réelle. Pour un flot à coût, distinguer coût d'arc, coût de sommet et valeur de l'objectif reconstruit.
- **Précédences et implications** : DAG + DP si acyclicité prouvée ; SCC puis condensation si cycles ; fermeture optimale via coupe si l'objectif et les implications s'y prêtent. Un cycle n'est pas toujours une impossibilité.
- **Seuil optimal** : remplacer « minimiser le maximum » par une question de faisabilité peut révéler BFS, couplage ou greedy. Inclure le coût du test répété dans la complexité finale.
- **Requêtes et mises à jour** : envisager offline, balayage, compression ou rollback si l'ordre peut changer sans modifier le problème. Une compression préserve l'ordre mais pas les distances numériques sans adaptation.

Une réduction réutilise un résultat mathématique sous ses hypothèses exactes. Expliquer brièvement pourquoi elles s'appliquent à l'énoncé actuel ; ne pas explorer tout le catalogue lorsque la structure ne le justifie pas.

## Recherche exacte avec élagage

Pour branch and bound, définir explicitement minimisation ou maximisation. En minimisation : borne inférieure <= toute complétion du nœud ; incumbent = coût d'une solution faisable. Élaguer si borne >= incumbent lorsqu'une seule solution optimale suffit. Pour compter ou énumérer tous les optima, cette égalité peut supprimer des réponses et doit être traitée autrement. Inverser les inégalités pour maximisation.

Le branchement doit couvrir toutes les solutions ; une borne rapide mais invalide rend l'algorithme faux. Vérifier les bornes sur petits sous-problèmes contre leur optimum exhaustif. L'état de mémoïsation inclut les ressources et décisions encore pertinentes. Restaurer chaque mutation après exploration ; distinguer nœud infaisable et nœud non encore résolu.

Comparer coût de la borne, nœuds visités et mémoire du front. DFS peut économiser la mémoire ; best-first peut maintenir un front exponentiel. Une profondeur de 40 n'est pas « petite » sans étudier le branchement : 2^40 feuilles dépassent largement un budget courant. Sans arbre épuisé ou certificat approprié, annoncer « meilleure solution trouvée » et la borne/gap disponible, jamais « optimum prouvé ».

## Gagner un ordre de complexité

Identifier ce qui est recalculé : sous-problème, recherche linéaire, parcours complet, couple d'indices, état équivalent. Chercher ensuite une transformation précise : préfixes, ordre trié, deux pointeurs monotones, événement offline, prétraitement de requêtes, structure de recherche, état DP réduit ou algorithme plus adapté.

Estimer le nombre réel d'opérations et l'espace, y compris tas, états stockés, reconstruction et sortie. Prouver qu'une optimisation conserve les réponses avant de mesurer. « Optimal » peut désigner la valeur de la réponse ou la complexité de l'algorithme : ne pas affirmer une borne asymptotique optimale sans argument inférieur correspondant.

Si deux pistes restent en concurrence, tester celle dont une expérience courte peut trancher l'incertitude : contre-exemple pour un greedy, taille des états atteignables pour une DP, profil d'une borne pour une recherche. Après un échec, mettre à jour l'hypothèse plutôt que reprendre une variante de la même idée réfutée. Conserver le temps de test et de livraison selon [competition.md](competition.md).

## Réfuter puis vérifier

Exécuter les exemples fournis. Comparer ensuite candidat et oracle sur petites instances incluant zéros, égalités, impossibilités, déconnexions, multiplicités et hypothèses limites. Sauvegarder graine et entrée avant toute réduction d'un échec ; préserver les contraintes et la divergence pendant la simplification. Un test métamorphique doit avoir sa propre justification (renommage, changement d'échelle, ajout d'isolés, selon le problème).

Introduire, lorsque cela aide, un candidat volontairement faux pour vérifier qu'un piège connu est réellement détecté. Cela valide la force de ce test précis, pas l'exhaustivité de la suite. Retester le code final après la dernière modification pertinente.

## Exemple exécutable : choix pondérés incompatibles

**Problème de démonstration, distinct d'un énoncé utilisateur** : n choix de poids entiers non négatifs ; des paires incompatibles forment un graphe biparti. Maximiser la somme des choix retenus sans prendre les deux extrémités d'un conflit.

Le complément d'un ensemble indépendant est une couverture de sommets, donc valeur optimale = somme des poids - coût d'une couverture minimale. Colorer tous les composants ; rejeter un graphe non biparti au lieu d'appliquer la réduction hors hypothèses.

Construire source -> gauche avec capacité w(u), droite -> puits avec capacité w(v), et gauche -> droite pour chaque conflit, de capacité INF = somme des poids + 1. Une coupe de coût <= somme des poids existe ; une coupe minimale ne traverse donc aucun arc de capacité INF. Elle définit la couverture (gauche côté puits) union (droite côté source), et réciproquement toute couverture donne une coupe de même coût. Le complément est la sélection optimale. Flot entier ; poids nuls et composants isolés autorisés.

`scripts/demo_hard.py` implémente cette réduction avec Dinic itératif, reconstruit une sélection et la compare à l'énumération indépendante de tous les sous-ensembles. Complexité générique O(V² E) avec V=n+2 et E=O(n+m), espace O(n+m), sans prétendre à une meilleure borne pour cette variante. Le script teste aussi un greedy erroné, rejette un cycle impair et mesure une grande instance dont l'optimum est connu.

```powershell
python -B scripts/demo_hard.py --cases 1000 --seed 1729 --report hard-report.json
```

Le rapport est une preuve d'exécution de cet exemple. Il ne démontre pas que le skill résoudra tout problème Hard/Very Hard. Module et code originaux, sans dépendance externe ni copie des skills tiers évalués.
