---
id: "41640"
title: "Multiples de 11, mais ni de 3 ni de 5, jusqu'à 33 000"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, inclusion-exclusion, complementaire, multiples, divisibilite]
adapted_from: null
see_also: ["41639"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60439 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 4 (Формула включений и исключений), задача 02.105"
  url: "https://problems.ru/view_problem_details_new.php?id=60439"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60439.html"
---

## Statement

Combien y a-t-il d'entiers de $1$ à $33\,000$ qui ne sont divisibles ni par $3$, ni par $5$, mais qui sont divisibles par $11$ ?

## Hints

1. Écrivez un multiple de $11$ sous la forme $11m$. Dans quelle plage varie $m$ ?
2. $11m$ est-il divisible par $3$ ? Qu'est-ce que cela dit sur $m$ ?
3. Il reste à compter les $m$ de la plage qui ne sont divisibles ni par $3$ ni par $5$.

## Solution

Un multiple de $11$ s'écrit $11m$, avec $1 \leq m \leq 3\,000$ car $33\,000 = 11 \times 3\,000$.

Comme $3$ et $5$ sont premiers avec $11$, le nombre $11m$ est divisible par $3$ (ou par $5$) si et seulement si $m$ l'est. Il s'agit donc de compter les entiers $m$ de $1$ à $3\,000$ qui ne sont divisibles ni par $3$ ni par $5$.

Il y a $1\,000$ multiples de $3$, $600$ multiples de $5$, et $200$ multiples de $15$ (comptés deux fois). Il reste
$$3\,000 - 1\,000 - 600 + 200 = 1\,600 .$$

**Il y a $1\,600$ entiers qui conviennent.**
