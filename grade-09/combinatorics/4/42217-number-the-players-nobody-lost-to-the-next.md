---
id: "42217"
title: "Numéroter les joueurs : personne ne perd contre le suivant"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, tournoi, graphe-oriente, recurrence, chemin-hamiltonien]
adapted_from: null
see_also: []
same_as: ["2814"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78303 ; олимпиада Название Московская математическая олимпиада год Номер 25 Год 1962 вариант 1 Класс 10 Тур 2 задача Номер 5"
  url: "https://problems.ru/view_problem_details_new.php?id=78303"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78303.html"
---
## Statement

Lors d'un tournoi d'échecs, chaque participant a joué une partie contre chacun des autres (une partie peut se terminer par une victoire, une défaite ou un match nul).

Montrer qu'on peut numéroter les participants $P_1, P_2, \ldots, P_n$ de façon que, pour chaque $i$ de $1$ à $n-1$, le joueur $P_i$ n'ait **pas perdu** contre $P_{i+1}$.

## Hints

1. Fais d'abord les cas de deux, puis de trois joueurs, pour voir comment on peut ranger.
2. Raisonne par récurrence sur le nombre de joueurs : on sait ranger $n$ joueurs, on ajoute un joueur $C$.
3. Dans le rang $A_1, A_2, \ldots, A_n$, regarde le début : $C$ a perdu contre $A_1$, puis contre $A_2$, … jusqu'à un certain $A_m$. Où faut-il glisser $C$ ?

## Solution

On raisonne par récurrence sur le nombre $n$ de joueurs.

**Pour $n = 2$.** Les deux joueurs $U$ et $V$ ont joué une partie. Si $U$ n'a pas perdu, on prend $P_1 = U$, $P_2 = V$ ; sinon, $V$ n'a pas perdu contre $U$ et on prend $P_1 = V$, $P_2 = U$.

**Hérédité.** Supposons le résultat vrai pour $n$ joueurs, et considérons un tournoi à $n + 1$ joueurs. Choisissons l'un d'eux, $C$. Les $n$ autres forment un tournoi, qu'on peut donc numéroter $A_1, A_2, \ldots, A_n$ de façon que $A_i$ n'ait pas perdu contre $A_{i+1}$ pour tout $i$.

Insérons $C$ dans cette liste. Regardons les joueurs dans l'ordre $A_1, A_2, \ldots$ : on cherche jusqu'où $C$ a perdu contre tous.

- Soit $m$ le plus grand entier tel que $C$ ait perdu contre $A_1, A_2, \ldots, A_m$ (en prenant $m = 0$ si $C$ n'a pas perdu contre $A_1$).
- Si $m < n$, alors $C$ n'a pas perdu contre $A_{m+1}$ (sinon $m$ ne serait pas le plus grand).

Rangeons les joueurs ainsi : $A_1, \ldots, A_m, C, A_{m+1}, \ldots, A_n$ (si $m = 0$, $C$ est en tête ; si $m = n$, $C$ est en dernier).

Vérifions que personne ne perd contre le suivant :

- entre deux joueurs $A_i$ et $A_{i+1}$ qui sont restés voisins, rien n'a changé ;
- $A_m$ n'a pas perdu contre $C$, puisque $C$ a perdu contre $A_m$ (si $m \ge 1$) ;
- $C$ n'a pas perdu contre $A_{m+1}$ (si $m < n$).

Le rang convient donc pour $n + 1$ joueurs.

**Conclusion.** Pour tout nombre de joueurs, on peut numéroter les participants comme demandé.
