---
id: "41322"
title: "Trois coureurs qui se battent en rond"
grade: 8
theme: logic-reasoning
difficulty: 2
duration_min: 15
tags: [ordre, contre-exemple, construction, paradoxe]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35779 ; источник не указан (web-сайт) ; задача из книги Г. Штейнгауза «Задачи и размышления»"
  url: "https://problems.ru/view_problem_details_new.php?id=35779"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35779.html"
---

## Statement

Trois coureurs, Antoine, Bérénice et Chloé, ont disputé plusieurs courses de $100$ mètres
ensemble. En faisant le bilan, on constate :

- Antoine a battu Bérénice dans plus de la moitié des courses ;
- Bérénice a battu Chloé dans plus de la moitié des courses ;
- Chloé a battu Antoine dans plus de la moitié des courses.

Est-ce possible ?

## Hints

1. On a envie de dire non : Antoine est « meilleur » que Bérénice, qui est « meilleure » que
   Chloé… Mais « meilleur » veut seulement dire « plus d'une course sur deux ».
2. Essaie avec très peu de courses, par exemple trois.
3. Dans chaque course, les trois arrivent dans un certain ordre. Essaie de faire tourner les
   rôles d'une course à l'autre.

## Solution

C'est possible, avec seulement trois courses. Notons A, B, C les trois coureurs, et supposons
qu'ils arrivent dans les ordres suivants :

| | premier | deuxième | troisième |
|---|---|---|---|
| course 1 | A | B | C |
| course 2 | B | C | A |
| course 3 | C | A | B |

- A est devant B dans les courses $1$ et $3$ : deux courses sur trois.
- B est devant C dans les courses $1$ et $2$ : deux courses sur trois.
- C est devant A dans les courses $2$ et $3$ : deux courses sur trois.

Chacun bat le suivant dans plus de la moitié des courses.

**Oui, c'est possible.** La relation « battre l'autre le plus souvent » n'est pas transitive :
on ne peut pas toujours en déduire un classement des trois coureurs.

## Going further

C'est le même phénomène que le paradoxe de Condorcet sur les élections : trois électeurs qui
classent trois candidats dans les ordres ABC, BCA, CAB font que chaque candidat est battu par un
autre à la majorité.
