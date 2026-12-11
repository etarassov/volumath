---
id: "41422"
title: "Des mots avec cinq A et au plus trois B"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, anagrammes, combinaisons, disjonction-de-cas]
adapted_from: null
see_also: ["41421"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30352 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3 «Комбинаторика-1», задача 43"
  url: "https://problems.ru/view_problem_details_new.php?id=30352"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30352.html"
---

## Statement

Combien de mots peut-on écrire avec exactement cinq lettres A et au plus trois lettres B (et aucune autre lettre) ?

Par exemple AAAAA, BAAAAA et ABABAAB conviennent. Les mots n'ont pas besoin d'avoir un sens.

## Hints

1. Sépare les cas selon le nombre de lettres B : $0$, $1$, $2$ ou $3$.
2. Un mot avec cinq A et $k$ lettres B est déterminé par les places des B.

## Solution

Un mot formé de cinq A et de $k$ lettres B a $5 + k$ lettres, et il est entièrement déterminé par les places occupées par les B.

- $k = 0$ : un seul mot, AAAAA.
- $k = 1$ : le B peut être à l'une des $6$ places : $6$ mots.
- $k = 2$ : on choisit $2$ places parmi $7$ : $\frac{7 \times 6}{2} = 21$ mots.
- $k = 3$ : on choisit $3$ places parmi $8$ : $\frac{8 \times 7 \times 6}{6} = 56$ mots.

Au total : $1 + 6 + 21 + 56 = 84$.

**On peut écrire $84$ mots.**

## Going further

On remarque que $84 = \frac{9 \times 8 \times 7}{6}$ est aussi le nombre de mots formés de six A et trois B. Ce n'est pas un hasard. À un mot de l'énoncé, qui a $k \leq 3$ lettres B, ajoutons à la fin un A puis $3 - k$ lettres B : on obtient un mot de six A et trois B. Inversement, dans un mot de six A et trois B, effaçons le dernier A et tout ce qui le suit (ce ne sont que des B) : on retrouve un mot de l'énoncé. Les deux familles de mots se correspondent donc une à une.
