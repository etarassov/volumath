---
id: "42005"
title: "Au moins deux villes en impasse"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, arbre, raisonnement-par-l-absurde, demonstration]
adapted_from: null
see_also: ["42004", "42006", "42013", "42011"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35199 ; web-сайт (source primaire non précisée sur la page)"
  url: "https://problems.ru/view_problem_details_new.php?id=35199"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35199.html"
---

## Statement

Dans un pays, il y a plusieurs villes (au moins deux), et certaines paires de villes sont reliées par des routes. On sait que :

- de chaque ville, on peut aller dans n'importe quelle autre en suivant des routes ;
- les routes ne forment aucune **boucle** : si l'on part d'une ville et que l'on avance sans jamais emprunter deux fois la même route, on ne peut pas revenir à la ville de départ.

Montrer qu'il y a au moins **deux** villes d'où ne part qu'une seule route.

## Hints

1. Considérez un trajet qui passe par des villes toutes différentes, et prenez-en un de longueur maximale, c'est-à-dire avec le plus de villes possible.
2. Regardez ses deux villes extrémités. Que se passerait-il s'il partait d'une extrémité une route de plus ?

## Solution

Prenons un trajet $A_1, A_2, \ldots, A_k$ formé de villes **toutes différentes**, deux villes consécutives étant reliées par une route, avec $k$ le plus grand possible. Il existe : le nombre de villes est fini, et $k \ge 2$ puisqu'il y a une route.

Montrons que seule la route $A_1A_2$ part de $A_1$. Supposons qu'une autre route parte de $A_1$, vers une ville $B$ distincte de $A_2$.

- Si $B$ est l'une des villes $A_3, \ldots, A_k$, alors $A_1, A_2, \ldots, B, A_1$ est une boucle sans route répétée. C'est interdit.
- Si $B$ n'est pas dans le trajet, alors $B, A_1, A_2, \ldots, A_k$ est un trajet de villes toutes différentes avec $k + 1$ villes. C'est contraire au choix de $k$ maximal.

Dans les deux cas, on aboutit à une contradiction : de $A_1$ ne part que la route $A_1A_2$. Le même raisonnement, appliqué à l'autre extrémité, montre que de $A_k$ ne part qu'une seule route.

Comme $A_1 \ne A_k$, on a trouvé **deux** villes d'où ne part qu'une seule route.
