---
id: "41446"
title: "Des députés amis ou ennemis : les trios homogènes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [denombrement, double-comptage, complementaire, graphe]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 34862"
  url: "https://problems.ru/view_problem_details_new.php?id=34862"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/34862.html"
---

## Statement

Un parlement compte $30$ députés. Deux députés quelconques sont soit amis, soit ennemis, et chaque député est ami avec exactement $6$ autres.

Toute famille de trois députés forme une commission. Combien y a-t-il de commissions dont les trois membres sont **tous amis deux à deux**, ou **tous ennemis deux à deux** ?

## Hints

1. Combien y a-t-il de commissions possibles en tout ? Il suffit de retirer celles qui ne conviennent pas.
2. Une commission qui ne convient pas contient à la fois un couple d'amis et un couple d'ennemis. Combien de députés de la commission ont un ami et un ennemi parmi les deux autres ?
3. Compte, pour chaque député, les façons de choisir un de ses amis et un de ses ennemis.

## Solution

Il y a $\binom{30}{3} = \dfrac{30 \times 29 \times 28}{6} = 4\,060$ commissions. Appelons **mixtes** celles qui ne sont ni toutes amies ni toutes ennemies.

**Dans une commission mixte**, deux des trois couples ont le même type et le troisième l'autre type. Si $A$, $B$, $C$ sont les membres et que $AB$ et $AC$ sont de même type (par exemple amis) et $BC$ du type contraire, alors $B$ a un ami ($A$) et un ennemi ($C$) dans la commission, $C$ de même, tandis que $A$ a deux amis. Une commission mixte a donc **exactement deux** membres qui ont, dans la commission, un ami et un ennemi.

**Comptons de deux façons** les couples (député, commission mixte) où le député a, dans la commission, un ami et un ennemi.

- Par députés : chaque député a $6$ amis et $29 - 6 = 23$ ennemis. Il peut donc choisir un ami et un ennemi de $6 \times 23 = 138$ façons, et cela définit une commission mixte à trois membres. Au total, $30 \times 138 = 4\,140$ couples.
- Par commissions : chaque commission mixte compte exactement $2$ tels députés, donc il y a $2 \times (\text{nombre de commissions mixtes})$ couples.

Il y a donc $4\,140 \div 2 = 2\,070$ commissions mixtes, et il reste
$$4\,060 - 2\,070 = 1\,990$$
commissions dont les membres sont tous amis ou tous ennemis.

**Il y a $1\,990$ commissions convenables.**
