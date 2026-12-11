---
id: "41649"
title: "Une différence de deux carrés de 2ⁿ⁻¹ façons"
grade: 9
theme: arithmetic
difficulty: 3
duration_min: 25
tags: [denombrement, diviseurs, difference-de-deux-carres, nombres-premiers, bijection]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 34993 (la page ne donne pas d'autre source)"
  url: "https://problems.ru/view_problem_details_new.php?id=34993"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/34993.html"
---

## Statement

Soit $N$ un entier impair, produit de $n$ nombres premiers **distincts** (avec $n \geq 1$).

Montrer que $N$ peut s'écrire comme différence des carrés de deux entiers naturels (non nuls) d'exactement $2^{n-1}$ façons différentes.

(Exemple : $15 = 3 \times 5 = 4^2 - 1^2 = 8^2 - 7^2$, soit deux façons ; $n = 2$ donne bien $2^1 = 2$.)

## Hints

1. Factorisez $x^2 - y^2$.
2. Si $N = x^2 - y^2$, quels sont les deux facteurs $d = x - y$ et $e = x + y$ ? Que dire de leur parité ?
3. Combien de façons d'écrire $N$ comme produit $d \times e$ avec $d < e$ ?

## Solution

Si $N = x^2 - y^2$ avec $x > y \geq 1$, alors $N = (x - y)(x + y) = d \times e$, avec $d = x - y$ et $e = x + y$, et $d < e$.

Réciproquement, soit $N = d \times e$ avec $d < e$. Comme $N$ est impair, $d$ et $e$ sont impairs, donc $d + e$ et $e - d$ sont pairs : les nombres $x = \frac{e + d}{2}$ et $y = \frac{e - d}{2}$ sont entiers, $y \geq 1$ car $d < e$, et $x^2 - y^2 = de = N$.

Ainsi, **les écritures de $N$ comme différence de deux carrés correspondent une à une aux écritures $N = d \times e$ avec $d < e$** (deux écritures différentes donnent des $d$ différents, donc des couples $(x, y)$ différents).

*Combien y a-t-il de telles écritures ?* Un diviseur de $N$ est un produit de certains des $n$ nombres premiers : chacun est pris ou non, donc $N$ a $2^n$ diviseurs. Chaque diviseur $d$ a un partenaire $e = N / d$. Comme $N$ est sans facteur carré et supérieur à $1$, ce n'est pas un carré, donc $d \neq e$ toujours : les $2^n$ diviseurs se regroupent en paires $\{d, e\}$, et chaque paire donne exactement une écriture avec $d < e$. Il y a $2^n / 2 = 2^{n-1}$ écritures.

**$N$ est une différence de deux carrés de $2^{n-1}$ façons.**
