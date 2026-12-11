---
id: "41641"
title: "Une équation avec deux parties entières, x/10 et x/11"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, partie-entiere, disjonction-de-cas, division-euclidienne]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98025 ; Турнир городов, 11-й, 1989/1990, осенний тур, основной вариант, 8-9 классы, задача 1 (автор: фольклор)"
  url: "https://problems.ru/view_problem_details_new.php?id=98025"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98025.html"
---

## Statement

On note $\lfloor t \rfloor$ la partie entière de $t$ : le plus grand entier inférieur ou égal à $t$ (par exemple $\lfloor 3{,}7 \rfloor = 3$).

Combien l'équation
$$\lfloor x/10 \rfloor = \lfloor x/11 \rfloor + 1$$
a-t-elle de solutions parmi les entiers naturels $x$ ?

## Hints

1. Posez la division euclidienne de $x$ par $11$ : $x = 11k + r$ avec $0 \leq r \leq 10$.
2. Exprimez alors $\lfloor x/10 \rfloor$ en fonction de $k$ et $r$.
3. L'équation devient une condition sur $k + r$. Pour chaque $k$, combien de valeurs de $r$ conviennent ?

## Solution

Écrivons $x = 11k + r$ avec $k = \lfloor x/11 \rfloor$ et $0 \leq r \leq 10$. Alors
$$\frac{x}{10} = \frac{11k + r}{10} = k + \frac{k + r}{10}, \qquad \text{donc} \qquad \lfloor x/10 \rfloor = k + \left\lfloor \frac{k + r}{10} \right\rfloor .$$

L'équation $\lfloor x/10 \rfloor = k + 1$ équivaut à $\lfloor (k+r)/10 \rfloor = 1$, c'est-à-dire
$$10 \leq k + r \leq 19, \qquad \text{soit} \qquad 10 - k \leq r \leq 19 - k .$$

Pour chaque $k$, on compte les $r$ entre $0$ et $10$ qui satisfont cela.

- Pour $0 \leq k \leq 9$ : $r$ va de $10 - k$ à $10$, soit $k + 1$ valeurs. Total : $1 + 2 + \cdots + 10 = 55$.
- Pour $k = 10$ : $r$ va de $0$ à $9$, soit $10$ valeurs.
- Pour $11 \leq k \leq 19$ : $r$ va de $0$ à $19 - k$, soit $20 - k$ valeurs. Total : $9 + 8 + \cdots + 1 = 45$.
- Pour $k \geq 20$ : $19 - k < 0$ n'est pas possible, aucune solution.

Total : $55 + 10 + 45 = 110$. (Pour $k = 0$ on trouve $x = 10$, qui est bien un entier naturel.)

**L'équation a $110$ solutions.**
