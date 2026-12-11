---
id: "41221"
title: "Les solutions de x + y + z = 1000"
grade: 12
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, combinaisons-avec-repetition, equation-en-entiers, reformulation]
adapted_from: null
see_also: ["41205", "41204", "41236", "41216", "1403"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60406 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 3, задача 2.72"
  url: "https://problems.ru/view_problem_details_new.php?id=60406"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60406.html"
---

## Statement

Combien l'équation $x_1 + x_2 + x_3 = 1000$ a-t-elle de solutions

1. en entiers strictement positifs ?
2. en entiers positifs ou nuls ?

## Hints

1. Une solution, c'est une façon de ranger $1000$ boules identiques dans $3$ boîtes numérotées.
2. Pour la question 1, place $2$ barres dans les $999$ espaces entre les boules.

## Solution

Une solution $(x_1, x_2, x_3)$ correspond à un rangement de $1000$ boules identiques dans trois
boîtes : $x_i$ est le nombre de boules dans la boîte $i$.

**1. Strictement positifs.** Alignons les $1000$ boules et plaçons $2$ barres dans deux des
$999$ espaces entre boules voisines : les trois morceaux sont non vides et donnent $x_1$, $x_2$,
$x_3$. Il y a

$$\binom{999}{2} = \frac{999 \times 998}{2} = 498\,501$$

solutions.

**2. Positifs ou nuls.** On aligne $1000$ boules et $2$ barres, dans n'importe quel ordre :
$$\binom{1002}{2} = \frac{1002 \times 1001}{2} = 501\,501$$

solutions.

**Réponses : $498\,501$ solutions en entiers strictement positifs, $501\,501$ en entiers positifs ou nuls.**
