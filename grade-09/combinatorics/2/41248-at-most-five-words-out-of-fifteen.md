---
id: "41248"
title: "Au plus cinq mots parmi quinze"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, sous-ensembles, disjonction-de-cas]
adapted_from: null
see_also: ["41245"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30696 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 10 (solution rédigée ici, la source ne donne que la formule de la réponse)"
  url: "https://problems.ru/view_problem_details_new.php?id=30696"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30696.html"
---

## Statement

On dispose de $15$ mots différents. De combien de façons peut-on en choisir un ensemble de **au
moins un et au plus cinq** mots ? (L'ordre des mots ne compte pas.)

(Pour choisir $k$ objets parmi $n$ sans tenir compte de l'ordre, il y a
$\binom{n}{k} = \dfrac{n(n-1)\cdots(n-k+1)}{k(k-1)\cdots 1}$ choix.)

## Hints

1. Compte séparément les ensembles de $1$ mot, de $2$ mots, …, de $5$ mots.
2. Pour $k$ mots, de combien de façons peut-on les choisir parmi $15$ ?
3. Les cas s'excluent, il suffit d'additionner.

## Solution

Un ensemble de $k$ mots se choisit de $\binom{15}{k}$ façons. Les ensembles de tailles différentes
sont différents : on additionne les cinq cas.

| $k$ | $\binom{15}{k}$ |
|---|---|
| $1$ | $15$ |
| $2$ | $\dfrac{15 \times 14}{2} = 105$ |
| $3$ | $\dfrac{15 \times 14 \times 13}{3 \times 2 \times 1} = 455$ |
| $4$ | $\dfrac{15 \times 14 \times 13 \times 12}{4 \times 3 \times 2 \times 1} = 1365$ |
| $5$ | $\dfrac{15 \times 14 \times 13 \times 12 \times 11}{5 \times 4 \times 3 \times 2 \times 1} = 3003$ |

Le total est $15 + 105 + 455 + 1365 + 3003 = 4943$.

**Il y a $4943$ façons de choisir de un à cinq mots parmi quinze.** Si l'on accepte aussi l'ensemble
vide, on en compte une de plus : $4944$.
