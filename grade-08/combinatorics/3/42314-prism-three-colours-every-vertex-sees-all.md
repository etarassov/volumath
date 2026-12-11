---
id: "42314"
title: "Colorier un prisme avec trois couleurs"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [coloriage, graphe, double-comptage, construction, parite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98469 ; Турнир городов, 21-й, 1999/2000, весенний тур, тренировочный вариант, 8-9 класс, задача 3 (Автор: Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98469"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98469.html"
---

## Statement

Un prisme a pour bases deux polygones à $n$ côtés, l'un au-dessus de l'autre. Chaque sommet est relié à ses deux voisins dans sa propre base et au sommet qui lui correspond dans l'autre base : il y a donc $3$ arêtes en chaque sommet, et $2n$ sommets en tout.

On veut colorier les $2n$ sommets avec **trois couleurs** de façon que, pour chaque sommet, **les trois sommets auxquels il est relié aient trois couleurs différentes**.

a) Montrer que si $n$ est un multiple de $3$, une telle coloration existe.

b) Montrer que si une telle coloration existe, alors $n$ est un multiple de $3$.

## Hints

1. Pour la question a), coloriez les sommets d'une base dans l'ordre rouge, bleu, vert, rouge, bleu, vert, etc.
2. Pour la question b), comptez les arêtes qui joignent un sommet rouge et un sommet bleu. Combien y en a-t-il qui partent d'un sommet rouge ?
3. Comparez le nombre de sommets rouges, bleus et verts.

## Solution

**a)** Supposons $n = 3k$. On colorie les sommets d'une base, dans l'ordre autour du polygone, en rouge, bleu, vert, rouge, bleu, vert, ..., (cela se referme bien, puisque $n$ est un multiple de $3$). On colorie la seconde base de la même façon, de sorte que deux sommets qui se correspondent aient la même couleur. Un sommet quelconque est relié à ses deux voisins dans sa base, qui ont les deux **autres** couleurs que lui, et au sommet correspondant de l'autre base, qui a **la même** couleur que lui. Les trois sommets voisins ont donc trois couleurs différentes.

**b)** Supposons qu'une telle coloration existe. Soit $r$ le nombre d'arêtes qui joignent un sommet rouge à un sommet bleu.

- Chaque sommet rouge est relié à trois sommets de trois couleurs différentes : exactement un est bleu. Il part donc exactement une arête rouge-bleu de chaque sommet rouge, et il y a $r$ sommets rouges.
- De même, chaque sommet bleu est relié à exactement un sommet rouge : il y a $r$ sommets bleus.

Il y a donc autant de sommets rouges que de sommets bleus. Le même raisonnement avec les couleurs rouge et vert donne autant de sommets rouges que de sommets verts. Chaque couleur sert donc pour exactement un tiers des sommets : $2n$ est divisible par $3$. Comme $2$ et $3$ n'ont pas de diviseur commun, $n$ est divisible par $3$. $\blacksquare$
