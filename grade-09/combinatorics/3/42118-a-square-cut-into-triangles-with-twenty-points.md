---
id: "42118"
title: "Un carré découpé en triangles avec vingt points"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, graphe-planaire, formule-euler, double-comptage, triangulation]
adapted_from: null
see_also: ["17831"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30796 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 18"
  url: "https://problems.ru/view_problem_details_new.php?id=30796"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30796.html"
---

## Statement

On marque $20$ points à l'intérieur d'un carré. On les relie entre eux et aux quatre sommets du carré par des segments qui ne se coupent pas, de façon que le carré soit entièrement découpé en triangles (les triangles n'ont pour sommets que des points marqués ou des sommets du carré).

Combien obtient-on de triangles ?

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Considérez le dessin comme un graphe : $S$ points, $A$ segments (côtés du carré compris), $F$ régions.
2. Comptez de deux façons les côtés de toutes les régions : une fois région par région, une fois segment par segment. Combien de régions touche un côté du carré ? un segment intérieur ?
3. Combien y a-t-il de points en tout ?

## Solution

Il y a $S = 20 + 4 = 24$ points en tout. Notons $T$ le nombre de triangles et $A$ le nombre de segments, côtés du carré compris. Les régions du plan sont les $T$ triangles et la région extérieure : $F = T + 1$.

**Comptons les côtés de toutes les régions.**

- Région par région : chaque triangle a $3$ côtés, la région extérieure a $4$ côtés (ceux du carré). Cela fait $3T + 4$.
- Segment par segment : un segment intérieur est un côté de deux triangles ; un côté du carré est un côté d'un triangle et de la région extérieure. Dans les deux cas, chaque segment est compté **deux fois**. Cela fait $2A$.

Donc $3T + 4 = 2A$.

**La formule d'Euler** donne $S - A + F = 2$, soit $24 - A + (T + 1) = 2$, donc $A = T + 23$.

En remplaçant dans la première équation : $3T + 4 = 2(T + 23) = 2T + 46$, donc $T = 42$.

**On obtient $42$ triangles** (et $A = 65$ segments).

## Going further

Reprenez le calcul avec $n$ points marqués à l'intérieur du carré. Combien y a-t-il de triangles ? Comparez avec la méthode de l'exercice « Un carré découpé en triangles », qui n'utilise que la somme des angles.
