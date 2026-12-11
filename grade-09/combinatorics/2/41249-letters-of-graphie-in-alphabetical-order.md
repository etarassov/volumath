---
id: "41249"
title: "Les lettres de GRAPHIE, voyelles et consonnes dans l'ordre alphabétique"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, anagrammes, reformulation]
adapted_from: null
see_also: ["41243"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30699 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 13 (le mot russe est « ЭПИГРАФ » ; solution rédigée ici, la source ne donne que la formule de la réponse)"
  url: "https://problems.ru/view_problem_details_new.php?id=30699"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30699.html"
---

## Statement

Les lettres du mot GRAPHIE sont toutes différentes. De combien de façons peut-on les réordonner de
sorte que **les voyelles apparaissent dans l'ordre alphabétique** (A, puis E, puis I) **et les
consonnes aussi** (G, H, P, R) ?

(Les voyelles et les consonnes peuvent être mélangées : par exemple GAHPERI convient, car
les voyelles y sont dans l'ordre A, E, I et les consonnes dans l'ordre G, H, P, R.)

## Hints

1. Une fois qu'on sait **quelles places** occupent les voyelles, peut-on encore choisir l'ordre des voyelles entre elles ? Et celui des consonnes ?
2. Il suffit donc de compter les choix de places pour les trois voyelles.
3. Choisir $3$ places parmi $7$ : on peut les choisir l'une après l'autre en tenant compte de l'ordre, puis diviser par le nombre de façons d'ordonner trois places.

## Solution

Le mot a $7$ places, dont $3$ sont occupées par les voyelles A, E, I et $4$ par les consonnes
G, H, P, R.

Dès que l'on connaît l'ensemble des trois places des voyelles, tout le reste est imposé : les
voyelles doivent être dans l'ordre alphabétique, donc la première de ces places reçoit A, la
deuxième E, la troisième I. Les quatre autres places reçoivent G, H, P, R dans cet ordre.
Inversement, un mot qui convient est entièrement décrit par les places de ses voyelles. Il y a donc
autant de mots que de façons de choisir $3$ places parmi $7$ :
$$\binom{7}{3} = \frac{7 \times 6 \times 5}{3 \times 2 \times 1} = 35 .$$

**Il y a $35$ réordonnements qui conviennent.**

## Going further

Combien y en aurait-il si l'on exigeait seulement que les consonnes soient dans l'ordre
alphabétique, les voyelles étant libres ?
