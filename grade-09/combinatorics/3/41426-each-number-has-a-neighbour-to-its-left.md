---
id: "41426"
title: "Chaque nombre a un voisin à sa gauche"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [permutations, bijection, sous-ensembles, puissances-de-deux]
adapted_from: null
see_also: ["2619"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97993 ; Турнир городов, 10-й турнир (1988/89), осенний тур, 9-10 класс, задача 3 ; «Квант», 1989, № 6, М1167 (автор А. Анджанс)"
  url: "https://problems.ru/view_problem_details_new.php?id=97993"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97993.html"
---

## Statement

On écrit les nombres $1, 2, 3, \ldots, N$ en ligne, dans un certain ordre, avec la règle suivante : chaque nombre $i$ qui n'est pas en première position doit avoir, **quelque part à sa gauche**, au moins l'un des nombres $i - 1$ ou $i + 1$.

Par exemple, pour $N = 5$, l'ordre $3, 4, 2, 5, 1$ convient, mais $3, 1, 2, 4, 5$ ne convient pas (aucun des nombres $0$ et $2$ n'est à gauche de $1$).

De combien de façons peut-on le faire ?

## Hints

1. Fais la liste pour $N = 3$, puis $N = 4$. Que remarques-tu ?
2. Soit $k$ le premier nombre. Où peut se trouver $1$ par rapport à $2$ ? Et $2$ par rapport à $3$ ?
3. Montre que les nombres plus petits que $k$ apparaissent dans l'ordre $k-1, k-2, \ldots, 1$, et ceux plus grands que $k$ dans l'ordre $k+1, \ldots, N$.

## Solution

Soit $k$ le nombre écrit en première position.

**Les petits nombres décroissent.** Supposons $k > 1$. À gauche de $1$ doit se trouver $0$ ou $2$ ; comme $0$ n'est pas écrit, $2$ est à gauche de $1$. À gauche de $2$ (si $2 \neq k$) doit se trouver $1$ ou $3$ ; or $1$ est à droite de $2$, donc $3$ est à gauche de $2$. En continuant ainsi, $k - 1$ est à gauche de $k - 2$, …, $2$ est à gauche de $1$ : les nombres $k-1, k-2, \ldots, 1$ apparaissent dans cet ordre, de gauche à droite.

**Les grands nombres croissent.** De même, si $k < N$, à gauche de $N$ doit se trouver $N - 1$ ($N + 1$ n'est pas écrit), à gauche de $N - 1$ doit se trouver $N - 2$, etc. Les nombres $k+1, k+2, \ldots, N$ apparaissent dans cet ordre.

**Une correspondance.** Un ordre valable est donc déterminé par l'ensemble $E$ des places (parmi les places $2, 3, \ldots, N$) occupées par les petits nombres : on y écrit $k-1, \ldots, 1$ dans l'ordre, et aux autres places $k+1, \ldots, N$ dans l'ordre. Le nombre $k$ lui-même est déterminé par $E$ : il y a $k - 1$ petits nombres, donc $k = |E| + 1$.

Inversement, pour n'importe quel ensemble $E$ de places parmi $2, \ldots, N$, posons $k = |E| + 1$ et remplissons comme ci-dessus. La règle est respectée : chaque petit nombre $j < k$ a $j + 1$ à sa gauche (c'est $k$ pour $j = k - 1$), et chaque grand nombre $j > k$ a $j - 1$ à sa gauche.

Il y a donc autant d'ordres valables que de sous-ensembles d'un ensemble de $N - 1$ places, c'est-à-dire $2^{N-1}$ (chaque place est dans $E$ ou n'y est pas).

**Il y a $2^{N-1}$ façons.**
