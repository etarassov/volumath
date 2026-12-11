---
id: "42104"
title: "Chevaliers, vassaux et barons"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, arbre, majoration, construction, maximum]
adapted_from: null
see_also: ["42101"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98105 ; Турнир городов, 13-й, 1991/92, осенний тур, основной вариант, 8-9 класс, задача 1 (автор Толпыго А.К.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98105"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98105.html"
---

## Statement

Dans un royaume, il y avait $32$ chevaliers. Certains étaient les vassaux d'autres chevaliers. Un chevalier ne peut avoir qu'un seul suzerain (le chevalier dont il est le vassal), et un suzerain est toujours plus riche que son vassal.

Un chevalier qui a au moins quatre vassaux porte le titre de baron. Dans ce royaume, la loi dit : « le vassal de mon vassal n'est pas mon vassal ».

Quel est le plus grand nombre possible de barons ?

## Hints

1. Combien de vassaux faut-il, au total, pour avoir $8$ barons ? Un même chevalier peut-il être le vassal de deux barons ?
2. Y a-t-il un chevalier qui ne peut être le vassal de personne ?
3. Pour la construction, il faut un baron « au sommet » qui a lui-même des barons parmi ses vassaux.

## Solution

**Il ne peut pas y avoir $8$ barons.** Supposons qu'il y en ait $8$ (ou plus). Chacun a au moins $4$ vassaux. Comme un chevalier n'a qu'un seul suzerain, les vassaux de deux barons différents sont toujours des chevaliers différents. Il y aurait donc au moins $8 \times 4 = 32$ chevaliers qui sont des vassaux.

Or le chevalier **le plus riche** du royaume n'est le vassal de personne, puisqu'un suzerain est plus riche que son vassal. Il y a donc au plus $32 - 1 = 31$ chevaliers qui sont des vassaux. C'est une contradiction : **il y a au plus $7$ barons**.

**$7$ barons sont possibles.** Appelons $R$ le plus riche des chevaliers. Voici un royaume :

- $R$ a $7$ vassaux : six barons $B_1, \ldots, B_6$ et un chevalier ordinaire $K$ ;
- chacun des barons $B_1, \ldots, B_6$ a exactement $4$ vassaux, qui sont $24$ chevaliers ordinaires, tous différents.

Cela fait $1 + 7 + 24 = 32$ chevaliers. Les barons sont $R$ (qui a $7$ vassaux) et $B_1, \ldots, B_6$ (qui en ont $4$ chacun) : il y en a $7$. La loi est respectée : les vassaux de $B_i$ ne sont pas des vassaux de $R$. Enfin, on peut classer les chevaliers du plus riche au plus pauvre en mettant $R$ d'abord, puis les barons, puis les chevaliers ordinaires.

**Le plus grand nombre de barons est $7$.**

## Going further

En dessinant un point par chevalier et un trait de chaque vassal vers son suzerain, on obtient un arbre. Quel est le nombre maximal de barons si le royaume compte $n$ chevaliers et qu'un baron doit avoir au moins $k$ vassaux ?
