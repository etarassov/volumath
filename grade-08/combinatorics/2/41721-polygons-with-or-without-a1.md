---
id: "41721"
title: "Avec ou sans A₁"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [bijection, injection, polygone, sous-ensembles]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 77985 ; Прасолов В. В., «Задачи по планиметрии», 4-е изд. (МЦНМО, 2001), гл. 27 «Индукция и комбинаторика», § 2"
  url: "https://problems.ru/view_problem_details_new.php?id=77985"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/77985.html"
---

## Statement

On place $16$ points $A_1, A_2, \ldots, A_{16}$ sur un cercle. On trace tous les polygones convexes dont les sommets sont pris parmi ces points (triangles, quadrilatères, …, jusqu'au polygone à $16$ sommets).

On range ces polygones en deux groupes : le premier contient ceux dont $A_1$ est un sommet, le second ceux dont $A_1$ n'est pas un sommet.

Quel groupe contient le plus de polygones ?

## Hints

1. Prenez un polygone du second groupe et ajoutez-lui le sommet $A_1$ : qu'obtient-on ?
2. Deux polygones différents du second groupe donnent-ils des polygones différents ?
3. Tous les polygones du premier groupe sont-ils obtenus de cette façon ?

## Solution

Prenons un polygone du second groupe, c'est-à-dire sans le sommet $A_1$. Ajoutons $A_1$ à ses sommets : comme tous les points sont sur le cercle, on obtient encore un polygone convexe, qui cette fois a $A_1$ pour sommet. Il est dans le premier groupe.

Deux polygones différents du second groupe donnent deux polygones différents : il suffit de retirer $A_1$ pour retrouver celui de départ. On associe ainsi à chaque polygone du second groupe un polygone du premier groupe, sans jamais en utiliser un deux fois. Le premier groupe a donc au moins autant de polygones que le second.

Mais les triangles qui ont $A_1$ pour sommet ne sont jamais obtenus : en leur retirant $A_1$, il ne resterait que deux points, ce qui n'est pas un polygone. Il y a de tels triangles, par exemple $A_1A_2A_3$. Le premier groupe a donc strictement plus de polygones.

**Réponse : le premier groupe, celui des polygones qui ont $A_1$ pour sommet.**

## Going further

L'écart est exactement le nombre de triangles $A_1A_iA_j$, c'est-à-dire le nombre de façons de choisir deux points parmi $A_2, \ldots, A_{16}$ : $\frac{15 \times 14}{2} = 105$.
