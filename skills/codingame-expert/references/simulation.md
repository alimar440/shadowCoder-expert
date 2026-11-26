# Simulation fidèle et juge interactif

## Source de vérité

Préférer le referee officiel, fixé à un commit, lorsqu'il est disponible. Vérifier sa licence avant redistribution : un dépôt public sans licence explicite n'est pas réutilisable sous la licence du skill. Garder son téléchargement distinct des fichiers originaux. Fixer aussi versions du runtime, dépendances et cas.

Une simulation simplifiée est un outil de recherche, pas un validateur officiel. Documenter ses omissions. Avant de lui confier la sélection des plans, comparer des traces au moteur officiel : pas seulement le score final.

## Contrat du modèle

Écrire l'état complet et l'ordre des phases : lecture, commandes séquentielles, consommation des ressources, déplacements, événements d'arrivée, score, remise à zéro et revenus. Relever tie-breaks par identifiant, direction des liens, capacité partagée, arrondis et comportement d'une action refusée. Un graphe de plus courts chemins ne modélise pas à lui seul files d'attente, horaires ou voyageurs autonomes.

Pour les tests différentiels, démarrer d'une petite instance déterministe et exécuter les mêmes commandes dans les deux moteurs. Comparer après chaque phase positions, ressources, capacités, routes, score et objets supprimés. Au premier écart, conserver le replay et réduire la séquence sans violer les préconditions. Inclure commandes concurrentes, ex aequo, fin d'horizon et actions invalides.

## Mesurer un bot réel

Le harnais doit alimenter stdin tour par tour et lire une réponse flushée par tour ; ne pas transformer l'interaction en lecture globale de tout le fichier. Bornes sur durée d'un tour et d'une partie, fin de flux propre et nettoyage des processus enfants. Lancer uniquement du code de confiance : un subprocess n'est pas une sandbox.

Enregistrer par partie : commit du referee, hash du cas et du bot, commandes sans secrets, graine, code de sortie, erreurs d'actions, timeouts, score brut, statut final et trace d'entrée/sortie. Distinguer crash, timeout, échec de jeu, action ignorée et victoire. N'utiliser comme score qu'un résultat issu du referee, jamais une valeur annoncée par le bot.

Pour une recherche adversariale, tester plusieurs politiques et, sur petites instances, tous les mouvements possibles. Un simulateur choisissant toujours le voisin favorable ne prouve pas une défense. Pour une optimisation solo, un bot WAIT permet de vérifier protocole et calcul de zéro ; il ne valide pas un gain de score.
