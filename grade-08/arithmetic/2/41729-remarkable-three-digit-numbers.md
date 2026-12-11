---
id: "41729"
title: "Les nombres remarquables à trois chiffres"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [somme-des-chiffres, chiffres, minimum]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 86513 ; Московская математическая регата, 2000/01, 9 класс, задача 2.3"
  url: "https://problems.ru/view_problem_details_new.php?id=86513"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/86513.html"
---

## Statement

Un entier naturel est dit **remarquable** s'il est le plus petit de tous les entiers naturels qui ont la même somme des chiffres que lui. Par exemple, $19$ est remarquable : c'est le plus petit nombre dont la somme des chiffres vaut $10$.

Combien y a-t-il de nombres remarquables à trois chiffres ?

## Hints

1. Pour chaque valeur possible de la somme des chiffres, il y a exactement un nombre remarquable.
2. Quelles sommes de chiffres peut-on obtenir avec un nombre d'un ou deux chiffres ?
3. Quelles sommes de chiffres peut-on obtenir avec trois chiffres, mais pas avec deux ?

## Solution

Pour chaque valeur $s$ de la somme des chiffres, il y a exactement un nombre remarquable : le plus petit nombre dont la somme des chiffres vaut $s$.

- Un nombre d'au plus deux chiffres a une somme des chiffres au plus $9 + 9 = 18$, et toutes les sommes de $1$ à $18$ sont atteintes (par $1, 2, \ldots, 9$, puis $19, 29, \ldots, 99$). Pour $s \leqslant 18$, le nombre remarquable a donc au plus deux chiffres.
- Un nombre de trois chiffres a une somme des chiffres au plus $27$. Pour $s$ entre $19$ et $27$, aucun nombre d'un ou deux chiffres ne convient, mais il existe des nombres de trois chiffres (par exemple $199$ pour $s = 19$, $999$ pour $s = 27$). Le plus petit d'entre eux a trois chiffres.
- Pour $s \geqslant 28$, il faut au moins quatre chiffres.

Les nombres remarquables à trois chiffres correspondent donc aux sommes $19, 20, \ldots, 27$ : ce sont $199, 299, 399, \ldots, 999$.

**Réponse : il y en a $9$.**
