---
id: "41524"
title: "Un trapèze parmi soixante-quatre sommets"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [principe-des-tiroirs, polygone-regulier, paires, symetrie, geometrie-combinatoire]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79399 ; Московская математическая олимпиада, 44-я (1981), 9 класс, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=79399"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79399.html"
---

## Statement

On marque $64$ sommets d'un polygone régulier à $1981$ côtés. Montrer qu'il existe un trapèze dont les quatre sommets sont des sommets marqués.

## Hints

1. Combien de segments joignent deux sommets marqués ? Comparer à $1981$.
2. Numéroter les sommets de $0$ à $1980$. À quelle condition sur les numéros $i, j$ et $k, l$ les cordes $[ij]$ et $[kl]$ sont-elles parallèles ? Penser à la symétrie qui échange $i$ et $j$.
3. Montrer que deux cordes de même « somme » $i + j$ (modulo $1981$) sont parallèles, puis que le quadrilatère obtenu n'est pas un parallélogramme.

## Solution

**Numérotation.** Numérotons les sommets du polygone, dans l'ordre, par $0, 1, \ldots, 1980$ (numéros pris modulo $N = 1981$). Pour tout entier $s$, l'application $i \mapsto s - i$ (modulo $N$) est une symétrie axiale du polygone régulier. Elle échange $i$ et $j$ si $i + j \equiv s \pmod N$.

**Les cordes de même somme sont parallèles.** Soient deux cordes $[ij]$ et $[kl]$ telles que $i + j \equiv k + l \equiv s$. La symétrie d'axe correspondant à $s$ échange les extrémités de chacune de ces cordes, donc ces deux cordes sont perpendiculaires à l'axe : elles sont parallèles.

**Les segments.** Il y a $\frac{64 \times 63}{2} = 2016$ segments joignant deux sommets marqués. Chacun a une « somme » $i + j$ modulo $1981$, qui prend au plus $1981$ valeurs. Comme $2016 > 1981$, **deux segments différents ont la même somme** : ils sont parallèles.

**Un trapèze, pas un parallélogramme.** Ces deux segments n'ont pas d'extrémité commune (si $i + j \equiv i + l$, alors $j = l$). Ils sont deux cordes parallèles différentes d'un cercle, donc ils sont les deux côtés parallèles d'un quadrilatère convexe inscrit. Ce quadrilatère est un trapèze, sauf si c'est un parallélogramme. Or un parallélogramme inscrit dans un cercle est un rectangle, dont les diagonales sont des diamètres : il faudrait deux sommets du polygone diamétralement opposés. C'est impossible, car $1981$ est impair.

**Conclusion.** Il existe un trapèze dont les sommets sont des sommets marqués.
