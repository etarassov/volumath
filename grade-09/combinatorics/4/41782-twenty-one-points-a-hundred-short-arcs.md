---
id: "41782"
title: "Vingt et un points sur un cercle et cent petits arcs"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [recurrence, denombrement, minoration, cercle, paires]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97920 ; Турнир городов, VIII турнир (1986/1987), осенний тур, 9-10 класс, задача 7 ; журнал «Квант», 1987, № 7, задача М1055 (автор А. Ф. Сидоренко)"
  url: "https://problems.ru/view_problem_details_new.php?id=97920"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97920.html"
---

## Statement

On place $21$ points sur un cercle. Montrer qu'il existe au moins **cent** arcs de cercle, dont les extrémités sont deux de ces points, dont la mesure ne dépasse pas $120^{\circ}$.

(Pour deux points donnés, il y a deux arcs ; ils mesurent ensemble $360^{\circ}$, donc au plus un d'entre eux mesure $120^{\circ}$ ou moins. Il s'agit donc de montrer qu'au moins cent des paires de points sont « proches ».)

## Hints

1. Appelez « proche » une paire de points dont le plus petit arc mesure $120^{\circ}$ ou moins. Parmi trois points, peut-on avoir trois paires « éloignées » ?
2. Généralisez : avec $2n + 1$ points, il y a au moins $n^2$ paires proches. Essayez de le démontrer par récurrence sur $n$.
3. Pour passer de $2n+1$ à $2n+3$ points, retirez deux points $A$ et $B$ éloignés l'un de l'autre. Que dire des paires $AC$ et $BC$ pour un autre point $C$ ?

## Solution

Disons qu'une paire de points est **proche** si le plus petit des deux arcs qu'ils délimitent mesure $120^{\circ}$ ou moins, et **éloignée** sinon (le plus petit arc mesure alors plus de $120^{\circ}$, donc entre $120^{\circ}$ et $180^{\circ}$). On démontre plus généralement :

> Avec $2n + 1$ points sur un cercle, il y a au moins $n^2$ paires proches.

Pour $21$ points, $n = 10$, on aura bien au moins $100$ paires proches.

**Une remarque sur trois points.** Parmi trois points $A$, $B$, $C$ d'un cercle, au moins une paire est proche. En effet, les trois arcs consécutifs $x$, $y$, $z$ qu'ils découpent mesurent $360^{\circ}$ en tout. Si les trois paires étaient éloignées, chacun des trois arcs $x, y, z$ vérifierait $120^{\circ} < x < 240^{\circ}$ (car la paire correspondante est éloignée : son plus petit arc est supérieur à $120^{\circ}$, donc l'arc $x$ est compris entre $120^{\circ}$ et $240^{\circ}$). Alors $x + y + z > 360^{\circ}$, ce qui est absurde.

**Récurrence sur $n$.** Pour $n = 0$ : un seul point, $0 = 0^2$ paire, c'est vrai.

Supposons le résultat vrai pour $2n + 1$ points, et prenons $2n + 3$ points.

- S'il n'y a aucune paire éloignée, toutes les $\binom{2n+3}{2} = (2n + 3)(n + 1)$ paires sont proches, et $(2n+3)(n+1) \geqslant (n+1)^2$.
- Sinon, soit $\{A, B\}$ une paire éloignée. Retirons $A$ et $B$ : il reste $2n + 1$ points, donc au moins $n^2$ paires proches. Pour chacun de ces $2n + 1$ points $C$, d'après la remarque sur trois points, parmi $\{A, B\}$ éloignée, au moins l'une des paires $\{A, C\}$ et $\{B, C\}$ est proche. Ces $2n + 1$ paires sont distinctes entre elles et distinctes des paires déjà comptées (elles contiennent $A$ ou $B$). On obtient donc au moins $n^2 + (2n + 1) = (n+1)^2$ paires proches.

La propriété est vraie pour tout $n$, en particulier pour $n = 10$.

**Conclusion : avec $21$ points, il y a au moins $100$ arcs de mesure au plus $120^{\circ}$.**
