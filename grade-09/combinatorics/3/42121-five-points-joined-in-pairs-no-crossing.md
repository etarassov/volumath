---
id: "42121"
title: "Cinq points reliés deux à deux sans croisement ?"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, formule-euler, raisonnement-par-l-absurde, double-comptage]
adapted_from: null
see_also: ["42106", "42120", "42122"]
same_as: ["5712"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30800 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 22 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 40"
  url: "https://problems.ru/view_problem_details_new.php?id=30800"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30800.html"
---

## Statement

On place cinq points dans le plan et on relie chacun à chacun des quatre autres par une ligne (droite ou courbe), de façon que deux lignes ne se coupent jamais en dehors des points de départ.

Montrer que c'est impossible.

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Combien de lignes y a-t-il en tout ? Supposez que le dessin existe : combien de régions découpe-t-il ?
2. Combien de lignes borde au minimum chaque région ?
3. Comptez de deux façons les côtés de toutes les régions.

## Solution

Supposons que ce soit possible. On a $S = 5$ points et $A = \dfrac{5 \times 4}{2} = 10$ lignes ; le dessin est d'un seul tenant. D'après la formule d'Euler, $5 - 10 + F = 2$, donc $F = 7$ régions (la région extérieure comprise).

Chaque région est bordée par au moins $3$ lignes : le tour de la région ne peut pas se faire avec une seule ligne (elle ne revient pas sur son point de départ) ni avec deux lignes (il n'y en a qu'une entre deux points). Chaque ligne borde deux régions, un côté de chaque côté, donc le total des côtés des régions est $2 \times 10 = 20$. Mais $7$ régions bordées chacune par au moins $3$ lignes font au moins $7 \times 3 = 21$ côtés. Or $20 < 21$ : contradiction.

**Ce dessin est impossible.**
