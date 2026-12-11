---
id: "42310"
title: "Dix lignes de bus et leurs arrêts"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [construction, paires, graphe, ensembles]
adapted_from: null
see_also: ["41777"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 77917 ; Московская математическая олимпиада, 13-я, 1950, 9-10 класс, 2-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=77917"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/77917.html"
---

## Statement

Peut-on tracer dans une ville $10$ lignes de bus et placer des arrêts de façon que :

- quelles que soient les $8$ lignes choisies, il existe un arrêt qui n'est sur aucune d'elles ;
- quelles que soient les $9$ lignes choisies, elles desservent à elles toutes **tous** les arrêts ?

## Hints

1. Combien de lignes dessert un arrêt ? Pour que $9$ lignes desservent tout, chaque arrêt doit être sur au moins deux lignes. Essayez avec exactement deux.
2. Si chaque arrêt est desservi par exactement deux lignes, quelle paire de lignes faut-il pour qu'un arrêt échappe à $8$ lignes données ?
3. Créez un arrêt pour chaque paire de lignes.

## Solution

**Oui, c'est possible.** Numérotons les lignes de $1$ à $10$. Créons **un arrêt pour chaque paire de lignes** : l'arrêt $\{i, j\}$ est desservi exactement par les lignes $i$ et $j$ (on peut le réaliser concrètement en traçant $10$ droites deux à deux sécantes, sans trois droites concourantes, et en prenant leurs points d'intersection comme arrêts : il y en a $45$). 

- **Neuf lignes desservent tous les arrêts.** Choisissons $9$ lignes ; il manque une ligne $k$. Un arrêt $\{i, j\}$ est desservi par $i$ et $j$, et au plus l'une des deux est la ligne $k$ : l'autre est parmi nos neuf lignes. Donc l'arrêt est desservi.
- **Huit lignes laissent un arrêt de côté.** Choisissons $8$ lignes ; il en manque deux, $k$ et $l$. L'arrêt $\{k, l\}$ n'est desservi que par les lignes $k$ et $l$, aucune des huit lignes choisies : il échappe à toutes.

Les deux conditions sont donc remplies.
