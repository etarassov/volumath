---
id: "42103"
title: "Des segments qui se ramifient : 1001 extrémités libres ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, arbre, invariant, construction]
adapted_from: null
see_also: ["42101", "42102"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78020 ; Московская математическая олимпиада, 17-я, 1954, 9 класс, 2 тур, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=78020"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78020.html"
---

## Statement

On trace un segment $OA$. De l'extrémité $A$ partent ensuite cinq nouveaux segments $AB_1, AB_2, AB_3, AB_4, AB_5$. De chacun des points $B_i$, on peut tracer encore cinq nouveaux segments, ou n'en tracer aucun ; de chaque nouvelle extrémité, on peut à son tour recommencer, et ainsi de suite.

Une extrémité est dite **libre** si elle appartient à un seul segment (le point $O$ n'est pas compté).

Le nombre d'extrémités libres peut-il être égal à $1001$ ?

## Hints

1. Combien y a-t-il d'extrémités libres au début, quand il n'y a que le segment $OA$ ?
2. Quand on trace cinq segments à partir d'une extrémité libre, de combien le nombre d'extrémités libres change-t-il ?

## Solution

**Au début**, il n'y a que le segment $OA$ : une seule extrémité libre, $A$.

**Chaque fois** qu'on trace cinq segments à partir d'une extrémité libre, cette extrémité cesse d'être libre (elle appartient maintenant à six segments), et cinq nouvelles extrémités libres apparaissent. Le nombre d'extrémités libres augmente donc de $5 - 1 = 4$, quelle que soit l'extrémité choisie.

Après $k$ opérations de ce genre, il y a donc

$$1 + 4k$$

extrémités libres. Or $1001 = 1 + 4 \times 250$.

**Oui** : il suffit de faire $250$ opérations (en commençant par celle qui part de $A$, puis en choisissant à chaque fois n'importe quelle extrémité libre).

## Going further

Quels nombres d'extrémités libres peut-on obtenir ? Ce sont exactement les nombres de la forme $1 + 4k$, c'est-à-dire ceux qui ont pour reste $1$ dans la division par $4$. Le nombre $1002$, par exemple, est impossible.
