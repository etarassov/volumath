---
id: "42106"
title: "Relier des points sans croisement"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [graphe, graphe-planaire, degre, construction]
adapted_from: null
see_also: ["5712", "42121"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32992 ; ВМШ при 57 школе, 8 класс, 1997/98, занятие 9 « Графы », задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=32992"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32992.html"
---

## Statement

Peut-on placer dans le plan, sans qu'aucun segment n'en coupe un autre :

a) $4$ points, chacun étant relié par un segment aux trois autres ?

b) $6$ points, reliés par des segments de façon que de chaque point partent exactement $4$ segments ?

(Deux segments n'ont le droit de se rencontrer qu'en un de leurs points de départ.)

## Hints

1. Pour a), essayez de mettre un des quatre points à l'intérieur du triangle formé par les trois autres.
2. Pour b), essayez de mettre trois points à l'intérieur du triangle formé par les trois autres. Chaque point intérieur doit être relié à deux des trois points extérieurs et aux deux autres points intérieurs.

## Solution

**a) Oui.** Dessinons un triangle $ABC$ et plaçons un point $D$ à l'intérieur. En reliant $D$ à $A$, $B$ et $C$, chacun des quatre points est relié aux trois autres, et aucun segment n'en coupe un autre.

![Quatre points reliés deux à deux sans croisement](42106-figure-1.svg)

**b) Oui.** Dessinons un grand triangle $ABC$ et, à l'intérieur, un petit triangle $DEF$ avec $D$ près du côté $AB$, $E$ près du côté $BC$ et $F$ près du côté $CA$. Relions ensuite :

- $D$ à $A$ et à $B$ ;
- $E$ à $B$ et à $C$ ;
- $F$ à $C$ et à $A$.

![Six points, quatre segments par point](42106-figure-2.svg)

Vérifions que de chaque point partent exactement quatre segments :

| point | segments |
|---|---|
| $A$ | $AB$, $AC$, $AD$, $AF$ |
| $B$ | $BA$, $BC$, $BD$, $BE$ |
| $C$ | $CA$, $CB$, $CE$, $CF$ |
| $D$ | $DE$, $DF$, $DA$, $DB$ |
| $E$ | $ED$, $EF$, $EB$, $EC$ |
| $F$ | $FD$, $FE$, $FC$, $FA$ |

Sur le dessin, aucun segment n'en coupe un autre.

## Going further

Avec $5$ points reliés deux à deux, c'est impossible sans croisement : voir l'exercice « Cinq points reliés deux à deux ».
