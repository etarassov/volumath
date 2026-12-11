---
id: "42231"
title: "Cent points sans triangle : combien de segments au maximum ?"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, triangle, maximum, optimisation, construction]
adapted_from: null
see_also: ["7078", "8668"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35108 ; источник не указан на странице задачи"
  url: "https://problems.ru/view_problem_details_new.php?id=35108"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35108.html"
---
## Statement

On marque $100$ points dans le plan, trois quelconques d'entre eux n'étant jamais alignés. On relie certains couples de points par des segments. On sait qu'aucun triplet de segments ne forme un triangle (c'est-à-dire qu'il n'y a pas trois points reliés deux à deux).

Quel est le plus grand nombre de segments que l'on a pu tracer ?

## Hints

1. Pour trouver un exemple, partage les points en deux groupes et relie des points de groupes différents.
2. Pour la borne, choisis un point $P$ d'où partent le plus de segments possible, et appelle $d$ ce nombre. Parmi les $d$ voisins de $P$, peut-il y avoir deux points reliés ?
3. Tout segment a donc au moins une extrémité en dehors des voisins de $P$. Compte les segments à partir de ces points.
4. Combien vaut au maximum $(100 - d) \times d$ ?

## Solution

**Un exemple avec $2500$ segments.** Partageons les points en deux groupes de $50$, et relions chaque point d'un groupe à chaque point de l'autre groupe, sans aucun segment à l'intérieur d'un groupe. Cela fait $50 \times 50 = 2500$ segments. Il n'y a aucun triangle : dans un triangle, deux des trois points seraient dans le même groupe, et ils ne sont pas reliés.

**On ne peut pas faire mieux.** Soit $P$ un point d'où partent le plus de segments, et notons $d$ ce nombre. Soit $N$ l'ensemble des $d$ points reliés à $P$.

Deux points de $N$ ne sont jamais reliés entre eux : sinon, avec $P$, ils formeraient un triangle. Donc **tout segment a au moins une extrémité en dehors de $N$** (un segment dont les deux extrémités sont dans $N$ n'existe pas).

Il y a $100 - d$ points en dehors de $N$, et de chacun partent au plus $d$ segments (par le choix de $P$). Chaque segment est compté au moins une fois en partant d'un point hors de $N$, donc le nombre de segments est au plus $(100 - d) \times d$.

Or
$$(100 - d)\,d = 2500 - (d - 50)^2 \le 2500.$$

**Conclusion.** On ne peut pas dépasser $2500$ segments, et l'exemple en donne $2500$ : le maximum est $2500$.
