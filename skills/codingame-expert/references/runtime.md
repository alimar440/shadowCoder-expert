# Exécution et protocole

Python : bibliothèque standard, deque BFS, heapq Dijkstra, stdin.buffer en batch. read().split() multiplie la mémoire : lecture par lignes si gros volume. DFS itératif pour profondeur non bornée ; recursionlimit seul ne sécurise pas la pile. éviter alias de listes 2D, pop(0), concaténations répétées. Distance inaccessible : None/inf ou borne entière démontrée.

C++ : détecter compilateur et standard du juge. Environnement initial : GCC 6.3, exemples C++14. main complet, headers nécessaires, fast I/O batch. Déduire bornes de long long et produits ; __int128 pas universellement disponible. éviter ajout à INF, débordement signé, shifts excessifs et références invalidées par push_back.

Compilation : g++ -std=c++14 -O2 -Wall -Wextra -Wshadow solution.cpp -o solution.exe

Sanitizers address/undefined et assertions si disponibles ; dire explicitement si non exécutés.

CodinGame : stdout uniquement protocole, diagnostics stderr. EOF et nombre de cas selon énoncé. Interactif : pas de lecture globale jusqu'à EOF, une action valide par tour, flush, budget premier tour et tours suivants. Code final autonome sans import local du skill.
