---
id: "41441"
title: "Couper un collier en huit morceaux"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, cercle, reformulation]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30722 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 36"
  url: "https://problems.ru/view_problem_details_new.php?id=30722"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30722.html"
---

## Statement

Un collier est formé de $30$ perles toutes différentes, enfilées sur un fil fermé. On le coupe en $8$ morceaux, en ne coupant le fil qu'entre deux perles.

De combien de façons peut-on le faire ?

## Hints

1. Pour avoir $8$ morceaux sur un cercle, combien de coupures faut-il faire ?
2. Combien y a-t-il d'endroits où l'on peut couper ? Attention : le fil est fermé, il n'a pas de « début » ni de « fin ».

## Solution

Le fil est fermé : entre deux perles voisines il y a un « intervalle », et il y en a autant que de perles, donc $30$.

Sur un cercle, $8$ coupures donnent $8$ morceaux (alors que sur un fil ouvert il aurait fallu $7$ coupures). Couper le collier en $8$ morceaux, c'est donc choisir $8$ intervalles parmi les $30$. L'ordre des coupures est sans importance, et les perles étant toutes différentes, deux choix d'intervalles différents donnent deux découpages différents.

Le nombre de façons est
$$\binom{30}{8} = \frac{30 \times 29 \times 28 \times 27 \times 26 \times 25 \times 24 \times 23}{8!} = 5\,852\,925.$$

**Il y a $\binom{30}{8} = 5\,852\,925$ façons de couper le collier.**
