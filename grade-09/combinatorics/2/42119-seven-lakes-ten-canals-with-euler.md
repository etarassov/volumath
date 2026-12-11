---
id: "42119"
title: "Sept lacs, dix canaux : le pays des îles"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [graphe, graphe-planaire, formule-euler, connexite]
adapted_from: null
see_also: []
same_as: ["2021"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30795 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 17"
  url: "https://problems.ru/view_problem_details_new.php?id=30795"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30795.html"
---

## Statement

Dans le pays d'Ozerie, il y a sept lacs, reliés entre eux par dix canaux qui ne se croisent pas, et d'un lac on peut nager jusqu'à n'importe quel autre lac. Les canaux découpent la terre ferme en plusieurs morceaux : l'un d'eux est le « continent » (qui s'étend à l'infini), les autres sont des îles.

Combien y a-t-il d'îles ?

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Représentez chaque lac par un point et chaque canal par une ligne. Combien de régions le dessin découpe-t-il dans le plan ?
2. Une de ces régions n'est pas une île : laquelle ?

## Solution

Le dessin est formé de $S = 7$ points (les lacs) reliés par $A = 10$ lignes (les canaux) qui ne se coupent pas, et il est d'un seul tenant. D'après la formule d'Euler, le nombre $F$ de régions vérifie $7 - 10 + F = 2$, donc $F = 5$.

Une de ces cinq régions est le continent, la région extérieure. Les quatre autres sont des îles.

**Il y a $4$ îles.**
