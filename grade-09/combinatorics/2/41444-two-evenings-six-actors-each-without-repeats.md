---
id: "41444"
title: "Deux soirées, six acteurs chacune, sans doublon"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30740 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 54"
  url: "https://problems.ru/view_problem_details_new.php?id=30740"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30740.html"
---

## Statement

Une troupe de théâtre compte $20$ acteurs. De combien de façons peut-on choisir, pour deux soirées de suite, $6$ acteurs qui joueront chaque soir, de sorte qu'aucun acteur ne joue les deux soirs ?

## Hints

1. Occupe-toi de la première soirée, puis de la seconde.
2. Quand la première équipe est choisie, parmi combien d'acteurs peut-on choisir la seconde ?

## Solution

- Première soirée : on choisit $6$ acteurs parmi $20$, sans ordre : $\binom{20}{6} = 38\,760$ façons.
- Seconde soirée : les $6$ acteurs déjà passés sont exclus, on choisit donc $6$ acteurs parmi les $14$ restants : $\binom{14}{6} = 3\,003$ façons.

Les deux soirées sont distinctes (échanger les deux équipes donne un autre programme), et chaque choix de la première se combine avec chaque choix de la seconde :
$$\binom{20}{6} \times \binom{14}{6} = 38\,760 \times 3\,003 = 116\,396\,280.$$

**Il y a $\binom{20}{6}\binom{14}{6} = 116\,396\,280$ façons.**
