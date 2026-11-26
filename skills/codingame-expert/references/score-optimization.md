# Optimiser un score sous budget

## Choisir ce que l'on améliore

Extraire l'ordre exact de classement : faisabilité, complétion, score, temps, départages. Une somme de points ne justifie pas de sacrifier un scénario si la complétion passe avant le score. Distinguer vitesse de calcul et vitesse des personnages simulés.

Conserver un bot de référence autonome et son hash. Construire d'abord un plan faisable. Pour les décisions irréversibles, évaluer les futurs blocages et ressources immobilisées ; un bon rapport gain/coût immédiat ne prouve pas un bon choix global. Inclure horizon restant, entretien, capacité, congestion et valeur de conserver des ressources.

## Choisir une recherche selon la structure

| Structure exploitable | Méthode à essayer | Condition ou piège |
|---|---|---|
| Petit ensemble d'actions candidates | Évaluer toutes les actions | Inclure WAIT et les effets de seuil ; évaluer après validation |
| Plan modifiable avec gain local calculable | Hill climbing, échanges, insertions, suppressions | Plusieurs mouvements coordonnés peuvent être nécessaires ; diversifier les départs |
| Nombreux optima locaux | Recuit simulé | Accepter une dégradation delta<0 avec exp(delta/T), échelle cohérente, température positive |
| Séquence courte avec interactions fortes | Beam search | Dédupliquer les états complets, préserver une solution faisable ; largeur bornée |
| Affectation/capacité avec objectif séparable | Flot à coût, matching, DP | Vérifier que congestion et comportements autonomes ne cassent pas la réduction |

Le recuit doit conserver le meilleur état valide séparément de l'état courant. Un compteur d'itérations rend les tests reproductibles ; le bot soumis doit également respecter une échéance monotone et garder une marge pour sérialiser la réponse. Mesurer le coût de l'évaluateur avant de fixer largeur ou nombre d'itérations. Un MCTS n'est pas un remplacement automatique d'un simulateur fidèle.

## Rendre chaque expérience concluante

Comparer sur mêmes cartes, graines et limites de temps, en alternant l'ordre d'exécution. Séparer développement et validation finale avant de régler les paramètres. Présenter différences par cas, complétion, somme selon le barème, médiane et pire latence. Pour les bots stochastiques, répéter les graines ; rapporter dispersion et régressions, pas seulement le meilleur essai.

Rejeter une promotion si elle introduit des actions invalides, des dépassements de temps ou une perte de faisabilité. Un score partiel conservé après timeout ne fait pas du timeout une exécution correcte. À résultats proches de la variabilité, conserver la référence plus simple.

Les deltas d'évaluation et caches sont des optimisations ultérieures : comparer régulièrement à un recalcul intégral sur les mêmes états. Sauvegarder premier état divergent, action, graine et version du moteur. Ne jamais présenter l'absence de contre-exemple comme une preuve d'optimalité.
