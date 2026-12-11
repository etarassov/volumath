---
id: "42123"
title: "Chaque région a au moins trois côtés : 2A ≥ 3F"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, double-comptage, inegalite, demonstration]
adapted_from: null
see_also: ["42124", "42126"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30797 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 19 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 39 ; l'énoncé original ne précise pas que le dessin est d'un seul tenant et a au moins trois points ; l'inégalité est fausse pour un seul segment (A = 1, F = 1), ces hypothèses sont donc ajoutées"
  url: "https://problems.ru/view_problem_details_new.php?id=30797"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30797.html"
---

## Statement

On considère un dessin plan d'un seul tenant, formé de $S \geqslant 3$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités). Deux points sont reliés par au plus une ligne, et aucune ligne ne revient sur son point de départ. Le dessin découpe le plan en $F$ régions, la région extérieure comprise.

Montrer que $2A \geqslant 3F$.

## Hints

1. Posez sur chaque ligne deux marques : une dans chacune des régions qu'elle sépare (si la même région est de chaque côté de la ligne, les deux marques sont dans cette région).
2. Combien y a-t-il de marques en tout ?
3. Combien de marques, au minimum, y a-t-il dans chaque région ?

## Solution

Posons sur chaque ligne **deux marques**, une de chaque côté, dans les régions qu'elle borde. Le nombre total de marques est $2A$.

**Chaque région contient au moins $3$ marques.** Une région dont le bord n'est fait que d'une ou deux marques serait entourée par une seule ligne (qui reviendrait sur son point de départ : exclu) ou par deux lignes (qui relieraient les deux mêmes points : exclu), ou bien le dessin ne serait qu'un seul segment (exclu, car $S \geqslant 3$ et le dessin est d'un seul tenant). Le tour d'une région compte donc au moins $3$ côtés.

Il y a $F$ régions, chacune avec au moins $3$ marques. Le nombre total de marques est donc au moins $3F$. Comme ce total est aussi $2A$, on obtient $2A \geqslant 3F$. $\blacksquare$

## Going further

Dans quel cas a-t-on $2A = 3F$ ? Que pouvez-vous dire des régions ? (Penser au tétraèdre dessiné à plat.)
