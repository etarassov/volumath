---
id: "41602"
title: "Deux roues dentées édentées"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, majoration, principe-des-tiroirs]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31377 ; Иванов С.В., «Математический кружок», гл. 14 «Разные задачи», задача 33"
  url: "https://problems.ru/view_problem_details_new.php?id=31377"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/31377.html"
---

## Statement

Deux roues dentées identiques, de $14$ dents chacune, sont montées l'une sur l'autre sur un
même axe, dents exactement superposées. On casse alors quatre paires de dents superposées :
chacune des deux roues perd les mêmes quatre dents.

Montrer qu'on peut tourner la roue du dessus de façon que, vue d'en haut, l'ensemble forme une
roue complète, c'est-à-dire qu'à chacune des $14$ places il y ait au moins une dent.

## Hints

1. À part la position de départ, combien y a-t-il de positions où les dents des deux roues
   se superposent ?
2. Une position est mauvaise quand un trou de la roue du dessus tombe sur un trou de la roue
   du dessous. Pour un trou donné du dessus et un trou donné du dessous, combien de positions
   les mettent l'un sur l'autre ?
3. Compte au plus combien de positions sont mauvaises, et compare avec le nombre total de
   positions.

## Solution

Numérotons les places de $0$ à $13$ autour de l'axe. Faire tourner la roue du dessus de $r$
crans ($r = 1, 2, \ldots, 13$) donne $13$ positions différentes de la position de départ, où
les dents se superposent encore.

Une position est **mauvaise** s'il reste un trou, c'est-à-dire si un trou de la roue du
dessus tombe exactement sur un trou de la roue du dessous.

Prenons un trou $T$ de la roue du dessus et un trou $T'$ de la roue du dessous. Il y a **au
plus une** rotation qui amène $T$ sur $T'$. Si $T$ et $T'$ sont à la même place au départ, cette
rotation est la rotation nulle, qui n'est pas parmi nos $13$ positions. Il reste donc à compter
les couples $(T, T')$ où $T$ et $T'$ sont des trous à des places différentes : il y en a
$4 \times 3 = 12$.

Chaque mauvaise position est produite par au moins un de ces $12$ couples, donc il y a au plus
$12$ mauvaises positions. Comme il y a $13$ positions possibles, **au moins une n'est pas
mauvaise** : dans cette position, aucun trou du dessus n'est sur un trou du dessous, et les deux
roues ensemble forment une roue complète.

## Going further

Que se passe-t-il si l'on casse cinq paires de dents ? Combien de dents peut-on casser au
maximum sur des roues de $n$ dents pour que l'argument fonctionne encore ?
