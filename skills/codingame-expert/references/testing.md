# Vérification effective

Pour chaque problème, construire des tests issus du contrat et des invariants, pas seulement de l'implémentation. Exécuter les exemples exacts, minimum, maximum, impossibilité, égalités et cas pathologiques. Comparer un algorithme optimisé à une brute force indépendante : énumération de sous-ensembles/chemins simples, toutes permutations ou DP exhaustive sur petites instances selon le domaine.

Fixer et rapporter graine, nombre, distribution et bornes. L'oracle peut aussi être faux : vérifier ses résultats sur exemples manuels. Pour plusieurs sorties valides, vérifier faisabilité et objectif via un checker plutôt que comparer du texte. Floats : tolérance absolue/relative justifiée. Métamorphique : permutation des identifiants, ajout d'isolés, symétrie, mise à l'échelle si les propriétés le permettent.

## Outils inclus

`scripts/stress.py` prend trois commandes comme tableaux JSON d'arguments : candidate, oracle et generator. Generator reçoit la graine en dernier argument. Aucun shell. Timeout par processus ; il conserve entrée, sorties et métadonnées au premier échec. Comparaison par tokens par défaut, `--exact` pour octets. Pour un problème à sorties multiples/flottantes adapter un checker ; ce runner ne remplace pas un juge interactif. Exécuter seulement des programmes de confiance : ce n'est pas une sandbox. Sorties capturées en mémoire, donc borner leur taille.

Exemple depuis le dossier du skill :

```powershell
python scripts/demo.py --cases 1000 --seed 1729 --report demo-report.json
```

Pour éviter les différences de quoting JSON entre shells, lancer le stress depuis Python :

```python
import json, subprocess, sys
subprocess.run([
    sys.executable, "scripts/stress.py",
    "--candidate", json.dumps([sys.executable, "assets/shortest_path.py"]),
    "--oracle", json.dumps([sys.executable, "scripts/demo.py", "oracle"]),
    "--generator", json.dumps([sys.executable, "scripts/demo.py", "generate"]),
    "--cases", "100", "--seed", "42",
], check=True)
```

## Problème représentatif inclus

Graphe orienté, 1 <= n <= 100000, 0 <= m <= 300000, poids entiers 0..10^12. Lire `n m s t`, puis m lignes `u v w`, sommets 0..n-1. Afficher distance minimale ou -1. Boucles et parallèles permis. Exemple :

```text
4 4 0 3
0 3 99
0 1 2
1 2 0
2 3 3
```

Résultat : `5`. Les fichiers autonomes `assets/shortest_path.py` et `.cpp` sont les solutions. Dijkstra convient car les poids sont non négatifs ; à chaque extraction valide, aucun chemin passant par un sommet plus lointain ne peut améliorer la distance extraite. Les relaxations préservent des coûts de chemins réels. Complexité O((V+E) log(E+2)), espace O(V+E). Dans ces bornes, un chemin simple pèse au plus (V-1)*10^12 < 10^17, compatible avec long long.

`demo.py` compare les deux programmes par stdin/stdout à Bellman-Ford synchrone indépendant sur petits graphes. Il couvre 6 cas manuels, des graphes aléatoires avec boucles/parallèles/poids nuls/grands poids et une chaîne de 100000 sommets. Compilation C++14 si g++ disponible, sinon saut explicite. Le rapport indique mesures réelles incluant démarrage processus, pas consommation mémoire ni garantie de temps sur CodinGame. Les sanitizers ne sont pas exécutés par ce script.

## Contre-exemples et performances

Conserver échec, graine et commandes. Réduire l'instance en supprimant arêtes/éléments et simplifiant les valeurs tant que l'échec persiste et les contraintes restent valides ; distinguer échec candidat, oracle, générateur et timeout. Corriger puis rejouer cas réduit, exemples et stress.

Mesurer aussi densité, adversaires et maximums pertinents au problème réel ; la chaîne de démonstration ne couvre pas tous les profils. Utiliser horloge monotone, budget explicite et, si possible, mémoire maximale. Arrêter les tests selon le budget convenu ; ne pas confondre absence de contre-exemple avec preuve.
