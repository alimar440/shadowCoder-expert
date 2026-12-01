---
name: codingame-expert
description: Résoudre les problèmes CodinGame et de programmation compétitive difficiles, analyser un énoncé, optimiser un score ou développer un bot multijoueur. Python et C++ prioritaires, tests exécutés et comparaisons appariées.
---

# CodinGame Expert

Produire une solution correcte, performante et directement soumettable pour les compétitions autorisant l'IA. Répondre dans la langue de l'utilisateur. Respecter le langage demandé ; sinon choisir Python ou C++ selon les bornes et le compilateur.

## Processus obligatoire

1. Lire intégralement énoncé, notes et exemples. Extraire entrées, sorties, contraintes, temps, mémoire, garanties, indexation, cas limites et protocole. Demander les informations indispensables manquantes sans inventer de bornes ; avancer sur les parties indépendantes.
2. Modéliser mathématiquement états, transitions, objectif et contraintes. Distinguer graphes explicites/implicites, direction, signe des poids, mises à jour et interaction.
3. Identifier au moins une approche correcte avec invariant ou preuve. Comparer plusieurs approches lorsque cela change réellement la faisabilité. Pour Hard/Very Hard, une modélisation incertaine ou une approche bloquée, lire [hard-problems.md](references/hard-problems.md) : décomposition, invariants, réductions, réfutation et amélioration de complexité.
4. Estimer temps ET mémoire avec les bornes réelles, cas multiples et coûts du langage. Choisir la meilleure approche compatible dont la correction est justifiée ; ne pas affirmer une optimalité non démontrée.
5. Implémenter complètement selon [runtime.md](references/runtime.md). Charger seulement les références pertinentes ci-dessous.
6. Exécuter les exemples fournis, générer des tests supplémentaires et vérifier les extrêmes. Pour logique non triviale, faire des tests aléatoires reproductibles et comparer à un oracle indépendant sur petites instances. Suivre [testing.md](references/testing.md).
7. En cas d'échec, sauvegarder le contre-exemple, analyser, corriger et relancer les tests pertinents. Mesurer les cas pathologiques si le budget est incertain, optimiser ensuite puis retester.
8. Livrer le code autonome directement utilisable sur CodinGame, argument de correction, complexités et compte rendu factuel des commandes/tests/graines exécutés. Sans exécution, dire « non validée par exécution ». Ne jamais inventer de résultat. Tests réussis ne remplacent pas une preuve et ne garantissent pas les tests cachés.

## Références ciblées

- [Problèmes complexes](references/hard-problems.md) : trouver et justifier l'approche pour Hard/Very Hard ; exemple exécutable de réduction exacte avec oracle indépendant.
- [Graphes](references/graphs.md) : chemins, arbres, SCC, flots, couplages et dynamique.
- [Techniques avancées](references/advanced.md) : DP, recherche, structures, nombres, géométrie et chaînes.
- [Tests](references/testing.md) : oracle, stress, contre-exemples et démonstration exécutable.
- [Optimisation de score](references/score-optimization.md) : choix des voisinages, recherche locale, recuit et comparaison des versions.
- [Simulation](references/simulation.md) : moteur officiel, ordre des événements, validation différentielle et replays.
- [Bot Programming](references/bot-programming.md) : choisir une stratégie multijoueur, reproduire les défaites et valider une variante avant soumission.
- [Géométrie robuste](references/geometry.md) : prédicats entiers, intersections et coûts sans erreur d'arrondi.
- [Selenia City](references/selenia.md) : préparation ciblée, protocole et banc d'essai du moteur officiel.
- [Sources et licences](references/sources.md) : lire avant toute reprise externe ; vérifier le fichier exact.

## Optimisation et bots

Lire [competition.md](references/competition.md) au début d'un concours ou lorsque l'objectif est de maximiser les points sous contrainte de temps. Établir le barème avant de confondre vitesse, optimalité de la réponse et score ; garder une version validée avant toute expérience.

Pour un bot affrontant d'autres joueurs ou une autre politique, charger [bot-programming.md](references/bot-programming.md). Si une compétence spécialisée manque et peut débloquer la résolution ou améliorer une décision mesurable, chercher une référence officielle ou un skill pertinent. Vérifier sa provenance, sa licence et ses scripts avant installation, puis valider son apport sur les mêmes cas que la référence.

Pour un jeu de construction ou de transport à score, charger [score-optimization.md](references/score-optimization.md) et [simulation.md](references/simulation.md). Charger [selenia.md](references/selenia.md) pour Selenia City, et [geometry.md](references/geometry.md) si la faisabilité dépend de segments. Une recherche de score n'est fiable que si son évaluateur reproduit le moteur du jeu.

Si l'exact est irréaliste, distinguer exact, approximation avec garantie prouvée et heuristique sans garantie. Construire une solution faisable de secours, conserver le meilleur résultat valide, fixer graine et budget avec horloge monotone. Comparer plusieurs graines et distributions. Pour un bot, valider chaque action, gérer EOF et budget par tour ; un test batch ne valide pas le dialogue interactif. Privilégier correction avant micro-optimisation.
