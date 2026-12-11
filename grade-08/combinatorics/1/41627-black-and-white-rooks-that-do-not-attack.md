---
id: "41627"
title: "Une tour noire et une tour blanche qui ne se menacent pas"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 8
tags: [denombrement, principe-multiplicatif, echiquier]
adapted_from: null
see_also: ["0154"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 102877 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров, «АСА», 1994, гл. 3 (Комбинаторика-1), задача 013 ; кружок МЦНМО, 7 класс, 2004/2005, занятие 9"
  url: "https://problems.ru/view_problem_details_new.php?id=102877"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/102877.html"
---

## Statement

De combien de façons peut-on placer une tour noire et une tour blanche sur un échiquier $8 \times 8$ de
sorte qu'elles ne se menacent pas ?

(Une tour menace toutes les cases de sa ligne et de sa colonne.)

## Hints

1. Commencez par placer la tour noire : combien de choix ?
2. La tour noire étant posée, combien de cases sont interdites à la tour blanche ?
3. La case de la tour noire est comptée à la fois dans sa ligne et dans sa colonne.

## Solution

La tour noire peut être posée sur n'importe laquelle des $64$ cases.

Une fois qu'elle est posée, la tour blanche ne doit être ni dans sa ligne, ni dans sa colonne. La ligne et la
colonne de la tour noire contiennent $8 + 8 - 1 = 15$ cases en tout (la case de la tour noire appartient aux deux
et ne doit pas être comptée deux fois). Il reste donc $64 - 15 = 49$ cases pour la tour blanche,
quelle que soit la position de la tour noire.

Par le principe multiplicatif, le nombre de placements est $64 \times 49 = 3\,136$.

**Il y a $3\,136$ façons de placer les deux tours.**

On peut aussi raisonner ainsi : la tour blanche doit être dans l'une des $7$ lignes et l'une des $7$ colonnes
laissées libres par la tour noire, soit $7 \times 7 = 49$ cases.
