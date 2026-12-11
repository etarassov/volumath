---
id: "41764"
title: "Des sommes deux à deux et les restes modulo 3"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [paires, restes, congruences, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116634 ; Всероссийская олимпиада по математике, 2010-2011, 4-й вариант, 9 класс, задача 9.5 (автор И. И. Богданов)"
  url: "https://problems.ru/view_problem_details_new.php?id=116634"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116634.html"
---

## Statement

On choisit $2011$ entiers naturels et on écrit au tableau leurs $2011 \times 1005$ sommes deux à deux (chaque paire de nombres donne une somme).

Peut-il arriver qu'**exactement un tiers** des sommes écrites soit divisible par $3$, et qu'**exactement un tiers** des sommes laisse le reste $1$ dans la division par $3$ ?

## Hints

1. Combien de paires y a-t-il en tout ? Un tiers de ce nombre est-il un entier ?
2. Essayez les nombres de $1$ à $2011$. Combien laissent le reste $0$, $1$, $2$ dans la division par $3$ ?
3. Selon les restes de deux nombres, quel est le reste de leur somme ?

## Solution

**Oui, c'est possible.** Prenons les nombres $1, 2, \ldots, 2011$.

Parmi eux, $670$ sont des multiples de $3$ (reste $0$), $671$ laissent le reste $1$ (ce sont $1, 4, \ldots, 2011$) et $670$ laissent le reste $2$.

Le reste d'une somme ne dépend que des restes des deux termes :

- somme de reste $0$ : deux nombres de reste $0$, ou un de reste $1$ et un de reste $2$. Cela fait $\frac{670 \times 669}{2} + 671 \times 670 = 335 \times 669 + 671 \times 670$ sommes, soit $224\,115 + 449\,570 = 673\,685$ ;
- somme de reste $1$ : un nombre de reste $0$ et un de reste $1$, ou deux nombres de reste $2$. Cela fait $670 \times 671 + \frac{670 \times 669}{2} = 449\,570 + 224\,115 = 673\,685$ sommes.

Le nombre total de sommes est $2011 \times 1005 = 2\,021\,055$, et un tiers de ce nombre est $673\,685$.

Il y a donc exactement $673\,685$ sommes divisibles par $3$, et autant qui laissent le reste $1$ : l'exemple convient.

**Réponse : oui, par exemple avec les nombres de $1$ à $2011$.**
