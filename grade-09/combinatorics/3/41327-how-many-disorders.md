---
id: "41327"
title: "Combien de désordres sur l'étagère ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [permutations, paires, echanges, valeurs-intermediaires]
adapted_from: null
see_also: ["41326"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35561 ; источник не указан (web-сайт)"
  url: "https://problems.ru/view_problem_details_new.php?id=35561"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35561.html"
---

## Statement

Quelqu'un a rangé au hasard sur une étagère les $10$ tomes d'une collection, numérotés de $1$ à
$10$. On appelle **désordre** une paire de tomes dans laquelle le tome de plus grand numéro est à
gauche de l'autre. Pour le rangement obtenu, on compte le nombre $S$ de désordres.

Quelles valeurs $S$ peut-il prendre ?

## Hints

1. Quelle est la plus petite valeur possible ? La plus grande ?
2. Que devient le nombre de désordres quand on échange deux tomes voisins qui forment un
   désordre ?
3. Pars du rangement à l'envers et descends pas à pas.

## Solution

**Bornes.** $S$ est au moins $0$ (rangement dans l'ordre) et au plus le nombre total de paires de
tomes, $10 \times 9 / 2 = 45$ (rangement à l'envers, où toutes les paires sont des désordres).

**Toutes les valeurs de $0$ à $45$ sont atteintes.** Partons du rangement à l'envers, qui a
$45$ désordres. Tant que le rangement n'est pas dans l'ordre, il existe deux tomes **voisins** qui
forment un désordre (sinon les numéros croîtraient de gauche à droite et le rangement serait dans
l'ordre). Échangeons-les. Les autres paires ne changent pas (un tome différent des deux reste du
même côté de chacun d'eux), et la paire échangée cesse d'être un désordre : le nombre de désordres
diminue d'**exactement** $1$.

En répétant, on obtient des rangements avec $45, 44, 43, \ldots, 1, 0$ désordres : on passe par
toutes les valeurs.

**$S$ peut prendre toutes les valeurs entières de $0$ à $45$, et seulement celles-là.**
