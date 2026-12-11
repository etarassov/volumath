---
id: "41435"
title: "Les bonnes cases d'un carré latin"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [tableau, permutations, parite, double-comptage, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111870 ; Всероссийская олимпиада по математике, 2008, окружной этап, 10 класс, задача 08.5.10.2 (автор К. Чувилин)"
  url: "https://problems.ru/view_problem_details_new.php?id=111870"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/111870.html"
---

## Statement

On remplit un tableau de $n$ lignes et $n$ colonnes avec les nombres $1, 2, \ldots, n$, de façon que, dans chaque ligne et dans chaque colonne, les nombres soient tous différents. Les colonnes sont numérotées de $1$ à $n$ de gauche à droite.

Une case est dite **bonne** si le nombre qu'elle contient est strictement plus grand que le numéro de sa colonne.

Pour quelles valeurs de $n$ peut-on remplir le tableau de sorte que toutes les lignes contiennent le même nombre de bonnes cases ?

## Hints

1. Chaque colonne contient une fois chacun des nombres $1, \ldots, n$. Combien de bonnes cases dans la colonne $1$ ? dans la colonne $2$ ? En tout ?
2. Si toutes les lignes ont autant de bonnes cases, combien chacune en a-t-elle ? Cela doit être un entier.
3. Pour $n$ impair, essaie de remplir chaque ligne avec $n, n-1, \ldots, 1$, décalé circulairement d'une ligne à l'autre. Teste d'abord $n = 3$ et $n = 5$.

## Solution

**Le nombre total de bonnes cases.** Chaque colonne contient une fois chacun des nombres $1, \ldots, n$. Dans la colonne $j$, les bonnes cases sont celles qui contiennent $j + 1, \ldots, n$ : il y en a $n - j$. Au total :
$$(n - 1) + (n - 2) + \cdots + 1 + 0 = \frac{n(n-1)}{2}.$$

**Une condition nécessaire.** Si les $n$ lignes ont toutes le même nombre de bonnes cases, ce nombre vaut $\frac{n(n-1)}{2} : n = \frac{n-1}{2}$. Il doit être entier, donc **$n$ est impair**.

**Une construction pour $n$ impair.** Écrivons $n = 2k + 1$. Dans la première ligne, on écrit $n, n-1, \ldots, 2, 1$ ; chaque ligne suivante s'obtient en décalant la précédente d'un cran vers la gauche (le premier nombre passe à la fin). Chaque ligne contient tous les nombres une fois, et chaque colonne aussi, puisque les décalages successifs font passer chaque nombre par chaque colonne.

Comptons les bonnes cases d'une ligne. Dans la ligne obtenue après $s$ décalages ($0 \leq s \leq n - 1$), la case de la colonne $j$ contient le nombre $n + 1 - (j + s)$ si $j + s \leq n$, et $2n + 1 - (j + s)$ si $j + s > n$. Elle est bonne quand ce nombre dépasse $j$ :

- pour $j \leq n - s$ : il faut $n + 1 - s > 2j$, c'est-à-dire $j \leq \frac{n - s}{2}$ ;
- pour $j > n - s$ : il faut $2n + 1 - s > 2j$, c'est-à-dire $j \leq \frac{2n - s}{2}$.

Si $s$ est pair, $s = 2t$, cela fait $k - t$ cases du premier type ($j$ de $1$ à $k - t$) et, pour le second type, les $j$ de $n - s + 1$ à $n - t$, soit $t$ cases. Total : $k$.

Si $s$ est impair, $s = 2t + 1$, on trouve $j$ de $1$ à $k - t$ pour le premier type et de $n - s + 1 = 2k - 2t + 1$ à $n - t - 1 = 2k - t$ pour le second, soit $(k - t) + t = k$ cases.

Toutes les lignes ont donc $k = \frac{n-1}{2}$ bonnes cases. Exemple pour $n = 3$ :


| colonne 1 | colonne 2 | colonne 3 |
|:-:|:-:|:-:|
| $3$ | $2$ | $1$ |
| $2$ | $1$ | $3$ |
| $1$ | $3$ | $2$ |

Chaque ligne a exactement une bonne case : le $3$ ou le $2$ de la colonne $1$, ou le $3$ de la colonne $2$.

**Réponse : pour tous les $n$ impairs, et seulement pour eux.**
