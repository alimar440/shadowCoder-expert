# Concours : score, algorithme et temps disponible

## Commencer par le vrai objectif

Lire règles et fonction de score : puzzle exact (tests réussis), optimisation (qualité numérique), jeu (résultats contre adversaires), ou score incluant temps/mémoire. Relever formule, agrégation, pénalités, échéance, ressources et environnement du juge. Sans ces éléments, ne pas promettre que gagner des millisecondes ajoute des points. Ne jamais extrapoler un score local au classement caché.

Garder une première solution valide rapidement. Conserver code, hash, commandes, preuves, tests et résultats de cette référence. Chaque changement doit apporter soit un gain démontré, soit une hypothèse à tester dans un budget borné. Ne pas remplacer une solution validée par une expérience non testée à l'approche de l'échéance.

## Choix algorithmique avant les constantes

Raisonner sur le paramètre dominant, pas seulement n : densité, nombre de requêtes, largeur, capacité, alphabet, nombre de bits, taille de sortie. Examiner une alternative pertinente si elle réduit un ordre de grandeur, la mémoire, ou permet du prétraitement. Comparer temps asymptotique, espace, constantes et risque d'implémentation ; choisir sur les contraintes réelles. Une structure avancée n'est pas automatiquement meilleure.

Privilégier C++ lorsque les estimations et mesures montrent que Python manque de marge ; ne pas réécrire par réflexe une solution déjà confortable. Un meilleur algorithme Python peut battre une solution C++ asymptotiquement moins bonne. Compiler avec le standard réellement disponible sur le juge, pas seulement celui de la machine locale.

## Expériences de performance

Valider les résultats avant de comparer les temps. Utiliser cas minimums, typiques, maximums et adversaires ; échauffements, plusieurs répétitions, ordre alterné/aléatoire, graines identiques et même budget. Mesurer hors profiler pour le temps final ; le profiler sert à localiser le coût. Rapporter médiane et pire cas, inclure ou isoler explicitement démarrage et parsing. Un gain inférieur à la dispersion n'est pas établi. Mesurer la mémoire séparément : tracemalloc observe les allocations Python, pas tout le RSS natif.

Les benchmarks locaux ne certifient pas le temps sur CodinGame ; conserver une marge pour matériel différent et variance. Threads/processus, NumPy, extensions et outils de développement ne sont pas supposés autorisés ni installés sur le juge. Les dépendances de test restent locales, hors code soumis.

## Optimisation sans exact réaliste

Définir état faisable, moves, évaluation et validateur indépendants. Commencer par greedy valide ; envisager recherche locale, recuit simulé, beam search, multistart, MCTS ou recherche adversariale seulement si la structure le justifie. Pour alpha-beta : ordre des coups, iterative deepening et table de transposition avec types de bornes corrects ; pour MCTS : politique et budget explicités. Pas de méthode universelle gagnante.

Conserver l'incumbent valide et une action de secours. Horloge monotone, arrêt avant limite et contrôle du coût d'évaluation. Optimiser delta d'objectif et structures incrémentales avec comparaison à recalcul complet. Vérifier que cache/transposition contient tout l'état pertinent ; une collision de hash ne prouve pas l'égalité.

Comparer sur graines appariées et distributions variées, résultats faibles compris. Séparer corpus de réglage et corpus de validation pour éviter de suradapter les hyperparamètres. Respecter l'agrégation réelle du juge : moyenne de scores bruts n'est pas toujours comparable entre instances. Jeux : jouer les deux rôles si possible, compter nuls et adversaires multiples, ne pas prétendre à une amélioration fiable sur quelques parties.

## Débogage ciblé et gestion du temps

Au premier échec : reproduire, réduire, identifier le premier invariant violé, émettre une hypothèse et la tester. Si plusieurs corrections échouent, reconsidérer modèle et oracle au lieu d'empiler des rustines. Protéger la version validée et réallouer le temps selon gain attendu/coût/risque. Réduire les commentaires et rapports intermédiaires pendant le concours, sans supprimer preuve ou tests nécessaires.

Compléments installés utilisables si disponibles : `property-based-testing` pour générateurs, propriétés et réduction ; `python-performance-optimization` pour profilage. Ne charger que le complément utile, ne pas prendre des exemples génériques (map toujours plus rapide, concurrence, NumPy) pour des vérités de performance ou des permissions du juge. La présente procédure fonctionne aussi sans ces skills.
