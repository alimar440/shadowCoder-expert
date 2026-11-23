# Graphes : sélection et pièges

V compte tous les états, y compris masque, carburant ou temps modulo période ; E compte les arcs stockés. Ne fusionner deux états que si leurs futurs et coûts le permettent.

| Besoin | Algorithme et coût | Condition / invariant |
|---|---|---|
| Poids identiques | BFS O(V+E) | Marquer à insertion ; multi-source possible |
| Exploration | DFS/BFS O(V+E) | DFS itératif pour chaîne profonde ; pile active distincte de visité |
| Poids 0/1 | 0-1 BFS O(V+E) | Relaxer ; zéro devant, un derrière ; découverte non définitive |
| Poids non négatifs | Dijkstra tas O((V+E) log(E+2)) | Rejeter entrées périmées ; arrêt à extraction valide de cible |
| Cible dans graphe implicite | A* | Heuristique admissible, h(cible)=0 ; rouvrir états améliorés si h incohérente ; pas de gain garanti au pire cas |
| Poids négatifs | Bellman-Ford O(VE) | Relaxer depuis distance finie ; cycle négatif pertinent si accessible et peut atteindre cible |
| Toutes paires, petit dense | Floyd-Warshall O(V³), espace O(V³) | k externe ; min des arcs parallèles ; diagonale négative détecte cycle |
| DAG | Tri topologique + DP O(V+E) | Kahn doit retirer V sommets ; poids négatifs possibles |
| Composantes orientées | Tarjan/Kosaraju O(V+E) | Condensation DAG ; Tarjan : liens vers sommets encore en pile |
| Connectivité incrémentale | DSU amorti O(alpha(V)) | Taille/rang et compression ; pas de suppression |
| MST non orienté | Kruskal O(E log E), Prim O(E log V) | Déconnecté => forêt ou impossible selon contrat ; poids négatifs acceptés |
| Flot / coupe s-t | Dinic standard O(V²E) | Capacités >=0, s != t ; inverses résiduels corrects, arcs parallèles ; coupe par atteignabilité résiduelle finale |
| Couplage biparti | Hopcroft-Karp O(E sqrt(V)) | Partition prouvée, couches BFS et augmentations cohérentes ; général nécessite blossom |

## Extensions

- Capacité sommet : scinder entrée/sortie. Affectation : matching ou flot ; coût minimum demande coûts réduits/potentiels valides avant Dijkstra.
- DP arbre : ordre inverse puis rerooting pour toutes racines. LCA binary lifting : préparation O(V log V), requête O(log V). HLD + segment tree : chemin O(log² V).
- Ponts/articulations : ignorer identifiant de l'arête parent, pas tous les arcs vers parent dans multigraphe.
- Suppressions offline : inverser opérations si possible. Ajouts/suppressions offline : intervalles de vie + segment tree temporel + DSU rollback par taille SANS compression ; journaliser chaque mutation. Dynamique pleinement en ligne : problème distinct.
- Optimiser parcours : adjacency list/CSR, compression, voisins paresseux, sources répétées, graphe inversé. Recherche bidirectionnelle seulement avec arrêt prouvé.

Tests : cible découverte trop tôt, poids nul, boucle, parallèles, isolé, source=cible, chaîne, étoile, dense, distances >32 bits. Flot : capacité zéro, goulot et réacheminement résiduel. SCC : lien vers composante terminée.

Sources : https://cp-algorithms.com/graph/dijkstra.html et https://github.com/kth-competitive-programming/kactl/tree/main/content/graph . Dinic KACTL utilise du scaling : ne pas lui attribuer automatiquement la borne du Dinic standard.
