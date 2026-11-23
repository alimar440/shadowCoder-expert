# Sources et licences

Consultation 2026-11-05, branches main via GitHub/web. Aucun extrait de code tiers embarqué ; guides et démonstrations rédigés pour ce skill. Branches susceptibles de changer.

- cp-algorithms : https://github.com/cp-algorithms/cp-algorithms ; LICENSE CC BY-SA 4.0 : https://github.com/cp-algorithms/cp-algorithms/blob/main/LICENSE . Article étudié : src/graph/dijkstra_sparse.md, tas avec doublons et rejet périmés. Retenu : critères de choix et démonstration autonome avec grandes distances. Pour adaptation protégée : attribution, lien, modifications et partage selon licence applicable.
- KACTL : https://github.com/kth-competitive-programming/kactl/blob/main/README.md décrit licences variables/incomplètes, macros communes, stress tests. content/graph/Dinic.h étudié : auteur chilli, licence CC0, variante scaling. Retenu : vérification par implémentation, tests différentiels et contrôle types/macros. Ne pas attribuer CC0 au dépôt entier ; vérifier aussi sources amont et références d'oracles.
- henotrix/CP-templates : https://github.com/henotrix/CP-templates . README et racine consultés : index étendu, dossiers language/sorting-searching-DP et tests. Aucune licence racine visible dans cette vue ; accès détaillé aux fichiers non obtenu. Usage limité à index de pistes : LIS, rollback DSU, DP avancée, Li Chao. Aucune reprise de code ni présomption que tous les sujets sont implémentés. Licence non confirmée => pas de redistribution.

Avant toute intégration future : identifier fichier et révision, lire licence/provenance, relever préconditions/types/complexité, comprendre macros, tester contre oracle indépendant. Sans permission claire, écrire une implémentation indépendante de l'algorithme. Public ne signifie pas librement redistribuable.
