---
id: "42126"
title: "Dessin à deux couleurs de points : au plus A/2 régions"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, double-comptage, inegalite, demonstration]
adapted_from: null
see_also: ["42120", "42123"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31110 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 42 ; l'hypothèse « d'un seul tenant » est ajoutée à l'énoncé original, qui ne la précise pas"
  url: "https://problems.ru/view_problem_details_new.php?id=31110"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31110.html"
---

## Statement

Les points d'un dessin plan sont coloriés en rouge et en bleu, de sorte que chaque ligne relie un point rouge à un point bleu. Le dessin est d'un seul tenant ; les lignes ne se coupent pas ; deux points sont reliés par au plus une ligne. On note $A$ le nombre de lignes et $F$ le nombre de régions (la région extérieure comprise), et on suppose $A \geqslant 2$.

Montrer que $A \geqslant 2F$.

## Hints

1. Faites le tour d'une région : de quelles couleurs sont les points que l'on rencontre successivement ?
2. En déduire que le tour d'une région a un nombre pair de côtés, et même au moins $4$.
3. Terminez comme dans l'exercice « Chaque région a au moins trois côtés ».

## Solution

**Le tour de chaque région compte au moins $4$ côtés.** En faisant le tour d'une région, on passe d'un point à un point de l'autre couleur à chaque ligne : les couleurs alternent. Pour revenir au point de départ, il faut donc un nombre **pair** de lignes. Un tour d'une seule ligne est impossible (une ligne relie deux points différents). Un tour de deux lignes signifierait que le bord est fait de deux lignes entre les mêmes points, ou d'une seule ligne parcourue dans les deux sens ; le premier cas est exclu, le second n'arrive que si le dessin n'est qu'une seule ligne, ce qui est exclu par $A \geqslant 2$. Le tour compte donc au moins $4$ côtés.

**Comptons.** Chaque ligne borde deux régions (une de chaque côté, éventuellement la même) : en additionnant les nombres de côtés de toutes les régions, on trouve $2A$. Il y a $F$ régions avec au moins $4$ côtés chacune, donc $2A \geqslant 4F$, c'est-à-dire $A \geqslant 2F$. $\blacksquare$

## Going further

Utilisez ce résultat avec la formule d'Euler pour retrouver que « trois maisons, trois puits » est impossible.
