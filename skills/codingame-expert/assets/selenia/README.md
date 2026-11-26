# Banc d'essai Selenia City

Ce kit exécute des bots Python avec le **referee officiel**, fixé au commit `d1cc8a14b1f43692f5ce52c17946ef9039d4cb0e`. Il ne simule pas approximativement les astronautes. Les cartes publiques ne sont pas confirmées comme identiques aux validateurs ODC.

Prérequis : Python 3.10+, Git, JDK 17+ avec `java` et `javac`, Maven. Le moteur utilise gameengine 4.5.0 ; Maven télécharge ses dépendances lors de la préparation. Aucun changement de PATH global n'est nécessaire : `--maven` accepte un chemin explicite.

Depuis ce dossier :

```sh
python bench.py --prepare
```

Cela télécharge séparément le dépôt officiel, compile le moteur et l'adaptateur, puis compare deux bots sur les mêmes trois cartes, deux fois par carte, dans un ordre mélangé reproductible. `wait_bot.py` vérifie le protocole et le score zéro ; `direct_bot.py` est une première référence avec tubes directs et capsules aller-retour, sans prétention d'optimalité.

Pour comparer vos bots :

```sh
python bench.py --agent reference=reference.py --agent candidate=candidate.py --cases test1.json test2.json test12.json --repeats 3 --output reports/comparison
python test_bench.py
```

Les chemins des bots sont relatifs au dossier depuis lequel la commande est lancée. Les noms de cartes désignent des fichiers dans `upstream/config/`. La graine `--seed` change l'ordre des exécutions, pas le contenu des cartes. Réserver d'autres cartes publiques à la validation finale avant de régler les heuristiques.

Le rapport JSON contient hashes des bots et des cas, commit du moteur, score brut issu de `metadata.points`, avertissements d'actions, nombre de tours, statut et temps de partie. Les traces complètes permettent d'inspecter les sorties et résumés. Le temps inclut le démarrage de la JVM ; ce n'est pas la latence par tour du bot. Le referee applique ses limites par tour, le harnais applique une limite globale de 60 secondes.

Le drapeau victoire du referee n'est pas le score brut. WAIT termine normalement avec zéro point et un échec de jeu : son protocole reste valide. À l'inverse, un timeout peut conserver des points partiels mais est inéligible pour promouvoir une version. Toute action ignorée rend également la partie inéligible. Comparer complétion et points selon le barème de la compétition, pas seulement le champ `eligible` technique.

Le moteur est téléchargé dans `upstream/`, ses dépendances dans `cache/`, et les traces dans `reports/`. Ils sont exclus de la distribution. Aucune licence explicite n'a été trouvée à la racine du dépôt officiel lors de cette préparation ; le kit original ne lui attribue pas sa licence MIT et ne redistribue pas ses fichiers. Les agents exécutés doivent être de confiance : ce kit n'est pas une sandbox. Sous Windows, un timeout global termine aussi l'arbre des processus ; sur les autres systèmes, le nettoyage des enfants reste une limite du harnais.
