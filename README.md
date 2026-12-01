# shadowCoder-expert

Skill pour Codex : résolution de problèmes CodinGame et de programmation compétitive, en priorité Python et C++. Conçu pour les compétitions autorisant l'IA.

Il guide la modélisation, le choix d'algorithme, la preuve de correction, l'analyse de complexité, l'implémentation et les tests effectivement exécutés. Le module Hard / Very Hard traite les invariants, réductions, états DP, élagages exacts et contre-exemples.

Le [guide Bot Programming](skills/codingame-expert/references/bot-programming.md) relie les règles d'un jeu multijoueur au choix de stratégie, au diagnostic d'une défaite et à la comparaison de variantes en match.

## Installation en ligne de commande

Prérequis : Node.js et npm, avec `npx` accessible.

Installer le skill depuis le dépôt public :

```sh
npx skills add alimar440/shadowCoder-expert --skill codingame-expert --agent codex -g -y
```

Sous Windows PowerShell, utiliser `npx.cmd` si l'exécution de `npx.ps1` est bloquée.

Vérifier la détection avant installation :

```sh
npx skills add alimar440/shadowCoder-expert --list
```

Installation depuis une copie locale du dépôt :

```sh
npx skills add . --skill codingame-expert --agent codex -g -y
```

Ouvrir une nouvelle conversation Codex après installation pour actualiser la découverte du skill.

## Utilisation

```text
Utilise $codingame-expert pour résoudre cet énoncé Very Hard en C++,
justifier l'algorithme, rechercher des contre-exemples et exécuter les tests :
[énoncé complet, contraintes, exemples, temps et mémoire]
```

Le skill peut aussi être sélectionné pour les demandes de plus court chemin, problèmes de graphes, analyse d'énoncé ou optimisation algorithmique.

## Vérifications reproductibles

Python 3.10+ pour les démonstrations. Bibliothèque standard uniquement ; le skill lui-même n'installe aucun paquet Python ni compilateur.

Depuis la racine du dépôt :

```sh
python -B skills/codingame-expert/scripts/demo_hard.py --cases 1000 --seed 1729
python -B skills/codingame-expert/scripts/demo.py --cases 1000 --seed 1729
python -B skills/codingame-expert/scripts/geometry_checks.py --self-test
```

La première démonstration résout un choix pondéré sous conflits bipartis par réduction à une coupe minimum, reconstruit une solution et la compare à un oracle exhaustif. La seconde compare Dijkstra à Bellman-Ford en Python et C++ ; elle compile le C++ avec `g++` s'il est disponible et annonce explicitement son absence sinon.

Le runner `scripts/stress.py` permet de comparer un candidat, un oracle et un générateur externe avec graines reproductibles, timeout et sauvegarde des échecs. Lire [le guide de tests](skills/codingame-expert/references/testing.md) pour son interface. Il traite des programmes batch de confiance et ne constitue pas une sandbox.

## Contenu et limites

- Un seul skill, autonome : `skills/codingame-expert/`.
- Guides ciblés : graphes, techniques avancées, problèmes difficiles, concours, exécution et vérification.
- Modules de score, simulation fidèle et géométrie robuste ; banc Selenia City dans `skills/codingame-expert/assets/selenia/`. Avec Git, JDK 17+ et Maven, lancer `python bench.py --prepare` depuis ce dossier. Le moteur officiel est téléchargé séparément, fixé à un commit et exclu de ce dépôt.
- Aucun compte, secret, configuration personnelle, compilateur ou dépendance de la machine d'origine n'est inclus.
- Les skills tiers `property-based-testing` et `python-performance-optimization` sont facultatifs et ne sont pas redistribués ici.
- Les exemples réussis ne garantissent pas la résolution de tout problème difficile ni les tests cachés. Une heuristique n'est jamais présentée comme une solution exacte.

## Sources et licence

Les guides et scripts de ce dépôt sont originaux, distribués sous [licence MIT](LICENSE). Les dépôts cp-algorithms, KACTL et CP-templates sont cités comme références externes ; leurs implémentations ne sont pas embarquées. Leurs licences restent distinctes. Voir [sources et licences](skills/codingame-expert/references/sources.md).
