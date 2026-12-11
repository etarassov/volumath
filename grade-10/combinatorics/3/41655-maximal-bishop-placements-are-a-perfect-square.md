---
id: "41655"
title: "Le nombre de façons de placer un maximum de fous est un carré parfait"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, echiquier, symetrie, rotation, principe-multiplicatif]
adapted_from: null
see_also: ["7265"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 102883 ; кружок МЦНМО, 7 класс, 2004/2005, занятие 9, задача 9.7"
  url: "https://problems.ru/view_problem_details_new.php?id=102883"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/102883.html"
---

## Statement

On place sur un échiquier $8 \times 8$ le plus grand nombre possible de fous sans que deux fous se menacent. (Un fou menace les cases de ses deux diagonales.)

Montrer que le nombre de ces placements est le carré d'un entier.

## Hints

1. Un fou reste toujours sur des cases de la même couleur. Un fou sur une case blanche peut-il menacer un fou sur une case noire ?
2. Que devient l'échiquier si on le fait tourner d'un quart de tour autour de son centre ?
3. Combien de placements maximaux y a-t-il sur les cases blanches ? sur les cases noires ?

## Solution

Un fou ne quitte jamais les cases d'une même couleur. Les fous sur cases blanches et ceux sur cases noires ne se menacent donc jamais : les deux colonies sont **indépendantes**.

Notons $k$ le plus grand nombre de fous qu'on peut placer sans conflit sur les cases blanches, et $n$ le nombre de façons de le faire. Un placement maximal sur tout l'échiquier est exactement un placement maximal sur les blanches, plus un placement maximal sur les noires (si l'un des deux n'était pas maximal, on pourrait ajouter un fou).

Faisons tourner l'échiquier d'un quart de tour autour de son centre. Cette rotation envoie une diagonale sur une diagonale, donc deux fous qui se menacent sur deux fous qui se menacent. Et elle envoie chaque case blanche sur une case noire (le côté de l'échiquier est pair). Les placements sur les cases noires sont donc exactement les images des placements sur les cases blanches : le maximum sur les noires est aussi $k$, atteint de $n$ façons.

Les placements maximaux sur tout l'échiquier sont donc au nombre de $n \times n = n^2$ : on choisit indépendamment un placement maximal sur les blanches et un sur les noires.

**Le nombre de placements est un carré parfait.** $\square$

*Pour aller plus loin.* On sait que le maximum est $14$ fous ($7$ sur chaque couleur) et un calcul par ordinateur donne $n = 16$, soit $256$ placements.
