---
id: "41703"
title: "Dix segments coupés dans le rapport 3 : 4"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [double-comptage, majoration, construction, segments]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64595 ; Турнир городов, XXIX турнир (2007/2008), весенний тур, тренировочный вариант, 8-9 класс, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=64595"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64595.html"
---

## Statement

On trace dans le plan $10$ segments de même longueur, et on marque tous leurs points d'intersection. Il se trouve que chaque point marqué partage **chacun** des segments qui passent par lui dans le rapport $3 : 4$, c'est-à-dire en deux morceaux de longueurs $3\ell$ et $4\ell$.

Quel est le plus grand nombre possible de points marqués ?

## Hints

1. Sur un segment donné, combien de points peuvent le partager dans le rapport $3 : 4$ ?
2. Par chaque point marqué passent au moins deux segments. Comptez les couples (point marqué, segment qui passe par ce point) de deux façons.
3. Pour l'exemple, pensez à un triangle équilatéral dont on prolonge les côtés de part et d'autre.

## Solution

Prenons les segments de longueur $7$ : un point qui partage un segment dans le rapport $3 : 4$ est à distance $3$ d'une extrémité et $4$ de l'autre.

**Au plus $10$ points.** Sur un segment, il n'y a que deux points de ce type : celui qui est à distance $3$ de la première extrémité, et celui qui est à distance $3$ de la seconde. Chaque segment porte donc au plus $2$ points marqués.

Comptons les couples (point marqué, segment passant par ce point). Il y en a au plus $10 \times 2 = 20$, puisque chaque segment en fournit au plus deux. D'autre part, un point marqué est un point d'intersection, donc au moins deux segments passent par lui. Avec $p$ points marqués, il y a donc au moins $2p$ couples. Ainsi $2p \leqslant 20$, et $p \leqslant 10$.

**Un exemple avec $10$ points.** Partons d'un triangle équilatéral de côté $1$. Sur chacun de ses côtés, posons un segment de longueur $7$ qui déborde de $3$ à chaque bout. Deux de ces segments se coupent seulement en un sommet du triangle, et ce sommet est à distance $3$ d'un bout de chacun d'eux : il partage les deux segments dans le rapport $3 : 4$. On obtient ainsi $3$ segments et $3$ points marqués.

On fait de même avec un carré de côté $1$ : $4$ segments de longueur $7$ qui débordent de $3$ à chaque bout. Deux segments posés sur des côtés opposés sont parallèles et ne se coupent pas, deux segments posés sur des côtés voisins se coupent seulement au sommet commun. Cela donne $4$ segments et $4$ points marqués.

![Un triangle équilatéral et un carré de côté 1 dont les côtés sont prolongés de 3 de chaque côté](41703-figure-1.svg)

Plaçons loin les uns des autres deux triangles et un carré de ce type : on obtient $3 + 3 + 4 = 10$ segments et $3 + 3 + 4 = 10$ points marqués, qui conviennent tous.

**Réponse : $10$ points.**
