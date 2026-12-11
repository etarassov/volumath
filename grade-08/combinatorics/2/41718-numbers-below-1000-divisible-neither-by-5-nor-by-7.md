---
id: "41718"
title: "Ni par 5 ni par 7"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [inclusion-exclusion, multiples, divisibilite, complementaire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76449 ; Московская математическая олимпиада, IV (1938), 2-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=76449"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76449.html"
---

## Statement

Combien y a-t-il d'entiers naturels inférieurs à $1000$ qui ne sont divisibles ni par $5$ ni par $7$ ?

## Hints

1. Il est plus facile de compter ceux qu'il faut retirer.
2. Combien y a-t-il de multiples de $5$ entre $1$ et $999$ ? Et de multiples de $7$ ?
3. Certains nombres sont retirés deux fois : lesquels ?

## Solution

On cherche parmi les nombres $1, 2, \ldots, 999$. On compte ceux qu'il faut retirer.

- Multiples de $5$ : $5, 10, \ldots, 995$, soit $995 \div 5 = 199$ nombres.
- Multiples de $7$ : $7, 14, \ldots, 994$, soit $994 \div 7 = 142$ nombres.
- Un nombre divisible par $5$ et par $7$ est divisible par $35$ : $35, 70, \ldots, 980$, soit $980 \div 35 = 28$ nombres.

En retirant $199 + 142$ nombres, on retirerait deux fois les $28$ multiples de $35$. On retire donc en tout $199 + 142 - 28 = 313$ nombres, et il reste

$$999 - 313 = 686 .$$

**Réponse : $686$ nombres.**
