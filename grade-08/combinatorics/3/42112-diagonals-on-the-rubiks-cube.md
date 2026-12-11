---
id: "42112"
title: "Des diagonales sur un Rubik's cube"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, cube, denombrement, raisonnement-par-l-absurde, cycle]
adapted_from: null
see_also: ["42113"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98010 ; Турнир городов, 10-й, 1988/89, весенний тур, тренировочный вариант, 9-10 класс, задача 4 (автор Фомин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98010"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98010.html"
---

## Statement

La surface d'un Rubik's cube ($3 \times 3 \times 3$) est formée de $6 \times 9 = 54$ petits carrés.

Peut-on tracer une diagonale dans chacun de ces $54$ petits carrés de façon que les diagonales, mises bout à bout, forment une seule ligne brisée sans auto-intersection (c'est-à-dire une ligne qui ne passe jamais deux fois par le même point) ?

## Hints

1. Comptez les sommets des petits carrés (les « nœuds ») sur la surface du cube.
2. Une ligne brisée qui n'a pas de point double et qui est faite de $54$ segments passe par combien de nœuds, au plus ?
3. Si un nœud est oublié par la ligne, que peut-on dire des diagonales des petits carrés qui entourent ce nœud ?

## Solution

**Les nœuds.** Comptons les sommets des petits carrés sur la surface du cube :

- les $8$ sommets du grand cube ;
- sur chacune des $12$ arêtes du grand cube, il y a $2$ nœuds entre les deux sommets : $12 \times 2 = 24$ ;
- à l'intérieur de chacune des $6$ faces, il y a $2 \times 2 = 4$ nœuds : $6 \times 4 = 24$.

Cela fait $8 + 24 + 24 = 56$ nœuds.

**La ligne oublie un nœud.** Supposons qu'une telle ligne existe. Elle est faite de $54$ segments (un par petit carré). Une ligne brisée sans point double faite de $54$ segments passe par $55$ nœuds si elle est ouverte, et par $54$ nœuds si elle est fermée. Dans les deux cas, comme il y a $56$ nœuds, **au moins un nœud $N$ n'est pas sur la ligne**.

**Les carrés autour de $N$.** Autour d'un nœud se trouvent $3$ petits carrés si $N$ est un sommet du grand cube, et $4$ petits carrés dans tous les autres cas. Dans chacun de ces carrés, la diagonale tracée ne passe pas par $N$ (la ligne ne passe pas par $N$) : c'est donc la diagonale qui joint les deux nœuds voisins de $N$ dans ce carré. Deux carrés consécutifs autour de $N$ ont un côté commun, qui part de $N$ et finit en un nœud voisin : ils ont ce nœud en commun. Les $3$ ou $4$ diagonales forment donc une ligne brisée **fermée**, de longueur $3$ ou $4$.

Mais notre ligne, qui a $54$ segments et n'a pas de point double, ne peut pas contenir une boucle fermée de $3$ ou $4$ segments (la seule boucle fermée contenue dans une ligne sans point double est la ligne elle-même, si elle est fermée, et elle a $54$ segments). C'est une contradiction.

**Non, ce n'est pas possible.**
