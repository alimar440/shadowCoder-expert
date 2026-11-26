# Géométrie entière pour réseaux de transport

Pour des coordonnées entières, utiliser les signes de produits vectoriels plutôt qu'une somme de distances flottantes. En C++, borner les produits avant de choisir int64 ; Python calcule en précision entière arbitraire.

Pour A=(ax,ay), B, C : cross(A,B,C)=(bx-ax)(cy-ay)-(by-ay)(cx-ax).

- C appartient au segment fermé AB si cross=0 et si ses deux coordonnées sont dans les intervalles des extrémités.
- AB et CD ont une intersection propre si les orientations de C et D par rapport à AB sont de signes strictement opposés, et réciproquement pour A et B par rapport à CD.
- Pour une intersection quelconque, ajouter les cas d'orientation nulle et d'appartenance au segment. Séparer les segments dégénérés, extrémités communes, chevauchements colinéaires et doublons.

Le prédicat « segments se coupent » et la règle « construction autorisée » sont différents. Si des tubes peuvent se rejoindre au même bâtiment, cette extrémité commune est autorisée, mais un autre bâtiment à l'intérieur du nouveau segment le bloque. Ne pas exclure toutes les arêtes incidentes sans traiter un chevauchement.

Pour un coût floor(k*distance(A,B)), calculer isqrt(k*k*((ax-bx)**2+(ay-by)**2)) lorsque k et les coordonnées sont entiers et positifs. Cela évite de sous-estimer un coût près d'un entier. Pour un coût par capacité, appliquer ensuite la formule exacte du jeu ; ne pas arrondir indépendamment des parties que le moteur additionne d'abord.

Tests : croisement en X, T, endpoint partagé, segments colinéaires disjoints, chevauchement, segment vertical, point intérieur et presque aligné. Comparer les prédicats à un oracle par fractions exactes sur petite grille ; vérifier symétrie par échange des segments et invariance par translation. Les primitives exécutables originales sont dans `scripts/geometry_checks.py` ; elles ne constituent pas à elles seules un validateur de toutes les actions d'un jeu.
