# Techniques avancées

| Domaine | Décision | Vérifier |
|---|---|---|
| DP et DP arbres | état minimal, transition, bases, ordre, réponse ; postordre et rerooting | Inaccessibilité distincte de zéro, double comptage, dépendances avant mémoire roulante |
| Bitmask DP | Petit paramètre k : O(k 2^k), O(k² 2^k), partitions souvent O(3^k) | Compter octets et états réels, aucun seuil universel |
| Greedy | Preuve par échange, coupe ou stays-ahead | Un tri intuitif ne suffit pas ; brute force pour contre-exemples |
| Backtracking | Variable contrainte, propagation, symétries, mémo | Restaurer mutations, état mémo complet, élagage sûr |
| Branch and Bound | Incumbent faisable + borne optimiste | Minimisation : borne inférieure, élaguer si >= incumbent ; absence initiale de solution |
| Binary Search on Answer | Prédicat monotone et test faisable | Prouver monotonie, bornes vrai/faux et frontière ; flottants par nombre borné d'itérations |
| Fenwick | Sommes ponctuelles/préfixes O(log n) | Index 1 interne ; sélection par rang seulement si fréquences non négatives |
| Segment tree | Monoïde associatif + neutre, opérations O(log n) | Ordre non commutatif ; lazy : composition des tags et longueur des segments |
| Sparse table | Statique idempotent, O(1) requête après O(n log n) | Somme non idempotente : pas de blocs chevauchants |
| DP optimisée | Divide-and-conquer, Knuth, CHT, Li Chao | Prouver monotonie/inégalités ; ordre des pentes et requêtes |
| Nombres | gcd, Euclide étendu, crible, factorisation, puissance modulaire, CRT | Inverse ssi gcd=1 ; Fermat seulement premier, valeur non nulle ; CRT non copremier exige compatibilité |
| Combinatoire | Factoriels/inverses si n < premier p, sinon Pascal ou méthode adaptée | Ne pas inverser zéro mod p ; distinguer objets, répétitions, n=0 |
| Géométrie | Orientation, intersections, enveloppe, balayage | Débordement produits, colinéaires, doublons, endpoints ; epsilon selon échelle, tri transitif |
| Chaînes | KMP/Z, trie, Aho-Corasick, suffix array/LCP, Manacher | Séparateur absent, motifs vides, chevauchements ; hash probabiliste avec collisions possibles |

Chercher compression, préfixes/différences, deux pointeurs monotones, offline, meet-in-the-middle O(2^(n/2)), décomposition racine, Mo sur requêtes réordonnables et bitsets. Isoler un oracle exact et le paramètre qui explose avant une optimisation Hard/Very Hard.

Mesurer les constantes : entiers/tuples/dictionnaires Python, copies et allocations C++, tableaux plats. Ne pas affaiblir les invariants pour micro-optimiser.

Pistes : https://cp-algorithms.com/ ; https://github.com/kth-competitive-programming/kactl/tree/main/content ; https://github.com/henotrix/CP-templates . L'index du dernier n'est pas une garantie d'implémentation ou de validation.
