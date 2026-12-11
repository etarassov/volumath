---
id: "42201"
title: "Lacs et rivières : trois qui partent, quatre qui arrivent"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [graphe, double-comptage, graphe-oriente, degre]
adapted_from: null
see_also: ["42202", "42203", "42204"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30819 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 041"
  url: "https://problems.ru/view_problem_details_new.php?id=30819"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30819.html"
---
## Statement

Dima rentre d'un pays de menteurs et raconte : « Là-bas, il y a plusieurs lacs reliés entre eux par des rivières. De chaque lac partent exactement trois rivières, et dans chaque lac arrivent exactement quatre rivières. »

Montrer que Dima se trompe.

## Hints

1. Une rivière commence dans un lac et finit dans un lac. Chaque rivière est donc comptée deux fois : une fois à son départ, une fois à son arrivée.
2. Appelle $n$ le nombre de lacs. Combien de rivières partent des lacs, en tout ?
3. Combien de rivières arrivent dans les lacs, en tout ? Compare les deux nombres.

## Solution

Notons $n$ le nombre de lacs, et comptons les rivières de deux façons.

**Premier comptage, par les lacs de départ.** Chaque rivière part d'un lac et d'un seul. Comme trois rivières partent de chaque lac, le nombre total de rivières est $3n$.

**Second comptage, par les lacs d'arrivée.** Chaque rivière arrive dans un lac et un seul. Comme quatre rivières arrivent dans chaque lac, le nombre total de rivières est $4n$.

Le nombre de rivières est le même dans les deux comptages : $3n = 4n$, donc $n = 0$. Or il y a plusieurs lacs : c'est une contradiction.

Dima se trompe : un tel pays n'existe pas. Plus généralement, dans un réseau où toutes les rivières relient deux lacs, le nombre total de rivières qui partent est égal au nombre total de rivières qui arrivent.
