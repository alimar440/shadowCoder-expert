# Bot Programming multijoueur

## Livrer une référence jouable

Extraire l'objectif, les départages, les actions légales, l'ordre de résolution et les limites par tour. Distinguer le score de la partie du classement du concours. Traiter séparément le premier tour si son budget diffère. Vérifier la ligue et relire ses règles après toute promotion qui modifie le jeu.

Séparer la lecture, la génération des coups légaux et la décision. Préparer d'abord une action légale de secours dérivée de l'état courant. Lire tout le tour puis produire exactement les lignes attendues, sans diagnostics sur stdout. Valider en match réel la lecture des tours, les fins de partie et les cas où aucune action offensive n'est disponible. Conserver le code de référence, son empreinte et ses traces.

## Choisir la stratégie selon le jeu

| Structure de décision | Approche à essayer | Piège à tester |
|---|---|---|
| Actions peu coûteuses, conséquences surtout immédiates | Greedy sur le gain marginal, avec règle de secours et départages stables | Deux actions se disputent une cible ou une ressource |
| Plan à plusieurs tours, adversaire prévisible, beaucoup d'états | Beam search avec déduplication et évaluation des états terminaux | Plusieurs chemins ont la même position mais des ressources ou délais différents |
| Duel déterministe, alterné et à somme nulle | Négamax avec alpha-bêta et approfondissement itératif | Horizon trop court, branche tactique forcée ou borne de transposition utilisée comme score exact |
| Actions simultanées | Tester plusieurs réponses adverses par action, éventuellement une matrice de gains sur les coups retenus | Donner à l'un des joueurs la connaissance du coup courant de l'autre |
| État partiellement observable ou résultats stochastiques | Plusieurs états plausibles et politiques adverses simples. Évaluer MCTS si les simulations sont assez nombreuses et représentatives | Exploiter une information cachée dans la décision ou régler la stratégie sur une seule politique |

Définir une évaluation cohérente avec le résultat officiel. Vérifier qu'elle préfère une victoire certaine à un avantage intermédiaire. En multijoueur, tester les effets du ciblage, de l'ordre de résolution et des tiers avant d'appliquer un modèle à deux joueurs. Utiliser le moteur officiel ou comparer les transitions du simulateur à ses traces selon [simulation.md](simulation.md).

## Partir de la première décision évitable

1. Conserver la trace d'une défaite ou d'un match instable, avec empreinte du bot, carte ou graine, adversaires, positions et résultat. Garder un état reproductible autour du premier événement qui fait basculer la partie.
2. Séparer erreur de protocole, action illégale, timeout, simulation divergente et décision faible. Pour une erreur de modèle, rejouer la même action dans les deux moteurs. Pour une décision faible, consigner les alternatives légales, leur évaluation et la meilleure réponse adverse connue.
3. Formuler une seule hypothèse testable. Exemple : un bot vise la cible la plus proche alors que son adversaire agit en premier à distance égale. Rejouer le tour avec une règle d'initiative correcte, puis tester le cas inverse où l'initiative nous appartient. Le changement doit préserver les autres situations.
4. Comparer un petit lot reproductible, puis valider sur d'autres cartes et adversaires. Garder les traces des régressions. Générer un contre-exemple ciblé si l'amélioration dépend d'une hypothèse non vérifiée.

## Respecter le budget au pire tour

Mesurer le temps par tour sur les états qui maximisent les actions, collisions ou entités. Compter le parsing, la recherche et l'écriture de la réponse. Choisir une échéance monotone avec marge. Borner aussi le nombre d'expansions pour faciliter les comparaisons reproductibles.

Garder la meilleure action légale immédiatement exécutable. Pour l'approfondissement itératif, publier uniquement le résultat d'une profondeur terminée. Vérifier l'échéance à l'intérieur des boucles coûteuses, en tenant compte du coût d'une simulation indivisible. Tester explicitement la sortie de secours en simulant la fin du budget.

## Comparer et soumettre

Apparier les versions par scénario, adversaires et position de départ. Avec l'API officielle, un replay à partir de `log.game_id` conserve les conditions du match. Vérifier les positions et adversaires dans les journaux et les options lorsqu'elles sont présentes. Pour couvrir les asymétries, utiliser plusieurs replays qui placent notre bot des deux côtés. Voir la [référence API CodinGame](https://www.codingame.com/api/v1/docs/api).

Relever les victoires, nuls selon les règles du jeu, places et erreurs par groupe d'adversaires. Une place identique sur deux parties différentes ne signifie pas un match nul. Distinguer résultat de test et classement officiel. Pour les bots stochastiques, répéter les essais et garder des cas hors réglage.

Si la soumission est autorisée, établir tôt une référence classée, puis ne promouvoir une variante que si elle améliore les résultats appariés et reste fiable. Vérifier la version actuellement soumise, les quotas, la fenêtre de jeu et la coordination d'équipe avant remplacement. Conserver le code soumis et suivre son évaluation officielle jusqu'à la fin.
