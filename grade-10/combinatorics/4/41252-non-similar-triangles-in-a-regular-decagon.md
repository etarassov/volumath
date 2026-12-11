---
id: "41252"
title: "Les triangles non semblables d'un décagone régulier"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, partition, angles-inscrits, geometrie-combinatoire]
adapted_from: null
see_also: ["3824", "41251"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78500 ; Московская математическая олимпиада, 1963 (9-й класс, 2-й тур, задача 3)"
  url: "https://problems.ru/view_problem_details_new.php?id=78500"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78500.html"
---

## Statement

On trace toutes les diagonales d'un décagone régulier (polygone régulier à $10$ côtés). Combien de
triangles **deux à deux non semblables** voit-on sur la figure ? (Les côtés d'un triangle sont des
morceaux de côtés ou de diagonales du décagone ; les sommets peuvent être des sommets du décagone
ou des points d'intersection de diagonales.)

## Hints

1. Place le décagone sur un cercle. Quelle est la direction d'une corde $[A_iA_j]$ ? Que dire de l'angle entre deux cordes quelconques ?
2. Les angles de tout triangle de la figure sont donc des multiples de quelle valeur ?
3. Un triangle est déterminé à une similitude près par ses angles. Combien de façons d'écrire $10$ comme somme de trois entiers strictement positifs, sans tenir compte de l'ordre ?
4. Pour chaque écriture, trouve un triangle qui a les angles correspondants parmi ceux dont les sommets sont des sommets du décagone.

## Solution

**Les angles sont multiples de $18^\circ$.** Les sommets du décagone régulier sont sur un cercle,
et deux sommets consécutifs sous-tendent un arc de $36^\circ$. Numérotons les sommets $A_0, A_1, \ldots, A_9$ dans le sens trigonométrique, $A_i$ étant à l'angle
$36^\circ \times i$ sur le cercle. La corde $[A_iA_j]$ est perpendiculaire à la bissectrice de l'angle
$\widehat{A_iOA_j}$, qui fait l'angle $18^\circ (i + j)$ avec l'axe de départ ; la droite $(A_iA_j)$ fait donc l'angle
$18^\circ (i + j) + 90^\circ = 18^\circ (i + j + 5)$ avec cet axe. Les côtés et les diagonales ont ainsi des
directions qui sont toutes des multiples de $18^\circ$, et l'angle entre deux d'entre eux est lui aussi
un multiple de $18^\circ$.

Les trois angles d'un triangle de la figure sont donc de la forme $18^\circ p$, $18^\circ q$,
$18^\circ r$ avec $p, q, r$ entiers strictement positifs et
$$18^\circ (p + q + r) = 180^\circ, \quad\text{soit}\quad p + q + r = 10 .$$

**Combien de triplets ?** Deux triangles dont les angles sont les mêmes sont semblables. Le nombre de
triangles non semblables est donc au plus le nombre d'écritures de $10$ comme somme de trois entiers
strictement positifs, à l'ordre près :
$$1+1+8,\ 1+2+7,\ 1+3+6,\ 1+4+5,\ 2+2+6,\ 2+3+5,\ 2+4+4,\ 3+3+4 .$$
Cela fait $8$ écritures.

**Chacune est réalisée.** Partageons les $10$ côtés du décagone en trois groupes de côtés
consécutifs, de $p$, $q$ et $r$ côtés, et joignons les trois sommets qui séparent ces groupes. Les
arcs interceptés valent $36^\circ p$, $36^\circ q$, $36^\circ r$, donc les angles du triangle valent
$18^\circ p$, $18^\circ q$, $18^\circ r$ (angles inscrits). Les $8$ triplets donnent bien $8$ triangles
de la figure, deux à deux non semblables.

**On voit $8$ triangles deux à deux non semblables.**
