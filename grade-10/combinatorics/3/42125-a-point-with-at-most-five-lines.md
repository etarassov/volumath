---
id: "42125"
title: "Un point d'où partent au plus cinq lignes"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, degre, raisonnement-par-l-absurde, inegalite]
adapted_from: null
see_also: ["42124"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30803 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 25 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 41"
  url: "https://problems.ru/view_problem_details_new.php?id=30803"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30803.html"
---

## Statement

On considère un dessin plan formé de points reliés par des lignes qui ne se coupent pas (sauf en leurs extrémités), deux points étant reliés par au plus une ligne.

Montrer qu'il existe un point d'où partent au plus cinq lignes.

## Hints

1. Raisonnez par l'absurde : supposez que de chaque point partent au moins six lignes.
2. Combien de lignes cela fait-il au moins, en fonction du nombre $S$ de points ? (Chaque ligne a deux bouts.)
3. On admet que, dans un tel dessin à $S \geqslant 3$ points, le nombre $A$ de lignes vérifie $A \leqslant 3S - 6$ (voir l'exercice « Au plus 3S − 6 lignes »).

## Solution

On admet que, pour un dessin plan à $S \geqslant 3$ points, le nombre de lignes $A$ vérifie $A \leqslant 3S - 6$ (c'est le sujet de l'exercice « Au plus 3S − 6 lignes »).

Si le dessin a au plus $2$ points, chaque point est relié à au plus $1$ autre : le résultat est clair. Supposons $S \geqslant 3$ et raisonnons par l'absurde : de **chaque** point partent au moins $6$ lignes.

Chaque ligne a deux bouts. En additionnant les nombres de lignes qui partent de chaque point, on compte donc chaque ligne deux fois : $2A \geqslant 6S$, soit $A \geqslant 3S$.

Mais $A \leqslant 3S - 6 < 3S$ : contradiction.

**Il existe donc un point d'où partent au plus cinq lignes.** $\blacksquare$
