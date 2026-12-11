---
id: "41765"
title: "Mille neuf cent quatre-vingt-neuf échanges peuvent-ils tout remettre en place ?"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [parite, invariant, permutations, paires]
adapted_from: null
see_also: ["41786"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30778 ; Генкин С. А., Итенберг И. В., Фомин Д. В., «Ленинградские математические кружки» (Киров: АСА, 1994), гл. 12 «Инвариант», задача 29"
  url: "https://problems.ru/view_problem_details_new.php?id=30778"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30778.html"
---

## Statement

On écrit en ligne les nombres $1, 2, 3, \ldots, n$ (avec $n \geqslant 2$). À chaque coup, on a le droit d'échanger deux nombres quelconques de la ligne (pas forcément voisins).

Après exactement $1989$ coups, la ligne peut-elle être de nouveau $1, 2, 3, \ldots, n$ ?

## Hints

1. Appelons une paire de nombres « en désordre » quand le plus grand est à gauche du plus petit. Au départ, combien y en a-t-il ?
2. Échangez deux nombres voisins : que devient le nombre de paires en désordre ?
3. Échangez deux nombres $a$ et $b$ séparés par $k$ nombres. Quelles paires changent d'état ?

## Solution

**Non, c'est impossible.**

Disons qu'une paire de nombres $\{x, y\}$ est **en désordre** si le plus grand des deux est écrit à gauche du plus petit. Au départ, aucune paire n'est en désordre. À la fin, la ligne est de nouveau $1, 2, \ldots, n$ si et seulement si aucune paire n'est en désordre.

Regardons l'effet d'un échange de deux nombres $a$ et $b$, entre lesquels il y a exactement $k$ autres nombres.

- La paire $\{a, b\}$ elle-même change d'état (en désordre devient en ordre, et réciproquement).
- Pour chacun des $k$ nombres $c$ situés entre $a$ et $b$, les paires $\{a, c\}$ et $\{b, c\}$ changent aussi d'état : par exemple si $a < c$ et $a$ est à gauche, après l'échange $a$ est à droite de $c$ et la paire $\{a, c\}$ est devenue en désordre ; on vérifie de même les autres cas. Cela fait $2k$ paires.
- Les autres paires (celles qui contiennent un nombre situé à l'extérieur de l'intervalle entre $a$ et $b$) ne changent pas d'état : le nombre extérieur reste du même côté des deux nombres échangés.

En tout, $2k + 1$ paires changent d'état : un nombre **impair**. Donc chaque échange change la **parité** du nombre de paires en désordre.

Au départ ce nombre est $0$ (pair). Après $1989$ échanges, un nombre impair de fois, il est impair, donc différent de $0$. La ligne n'est pas revenue à $1, 2, \ldots, n$.

**Réponse : non, c'est impossible ; il faudrait un nombre pair d'échanges.**
