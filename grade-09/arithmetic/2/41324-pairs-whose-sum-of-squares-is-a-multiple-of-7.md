---
id: "41324"
title: "Des couples dont la somme des carrés est multiple de 7"
grade: 9
theme: arithmetic
difficulty: 2
duration_min: 20
tags: [restes, carres, divisibilite, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76473 ; Московская математическая олимпиада, 1940, 7–8 классы, тур 2, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=76473"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76473.html"
---

## Statement

Combien y a-t-il de couples $(x, y)$ d'entiers compris entre $1$ et $1\,000$ tels que
$x^2 + y^2$ soit divisible par $7$ ?

(Les couples sont ordonnés : $(1, 2)$ et $(2, 1)$ sont deux couples différents.)

## Hints

1. Quels restes peut donner un carré dans la division par $7$ ?
2. Avec ces restes, à quelle condition la somme de deux carrés est-elle divisible par $7$ ?
3. Il reste à compter les multiples de $7$ entre $1$ et $1\,000$.

## Solution

**Les restes des carrés.** Le reste de $x^2$ dans la division par $7$ ne dépend que du reste $r$
de $x$. On calcule $r^2$ pour $r = 0, 1, \ldots, 6$ :

| $r$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| $r^2$ | $0$ | $1$ | $4$ | $9$ | $16$ | $25$ | $36$ |
| reste de $r^2$ | $0$ | $1$ | $4$ | $2$ | $2$ | $4$ | $1$ |

Un carré donne donc le reste $0$, $1$, $2$ ou $4$, et le reste $0$ seulement quand $x$ est
multiple de $7$.

**La condition.** $x^2 + y^2$ est divisible par $7$ quand la somme des deux restes vaut $0$ ou $7$.
Avec des restes pris parmi $0, 1, 2, 4$, deux restes non nuls donnent une somme entre $2$ et $8$
qui ne vaut jamais $7$ ($1 + 1$, $1 + 2$, $1 + 4$, $2 + 2$, $2 + 4$, $4 + 4$ font $2, 3, 5, 4, 6, 8$),
et un reste nul avec un reste non nul donne $1$, $2$ ou $4$. Il faut donc que les deux restes
soient nuls : **$x$ et $y$ sont tous les deux multiples de $7$**. Inversement, dans ce cas, $x^2$
et $y^2$ sont multiples de $49$, donc de $7$.

**Le comptage.** Comme $1\,000 = 142 \times 7 + 6$, il y a $142$ multiples de $7$ entre $1$ et
$1\,000$. On choisit $x$ parmi eux ($142$ choix), puis $y$ ($142$ choix) :

$$142 \times 142 = 20\,164.$$

**Il y a $20\,164$ couples.**
