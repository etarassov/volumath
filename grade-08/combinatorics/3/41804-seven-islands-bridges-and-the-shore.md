---
id: "41804"
title: "Sept îles, des ponts, et la rive du lac"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [parite, graphe, degre, lemme-des-poignees-de-main, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30424 ; Ленинградские математические кружки (Генкин, Итенберг, Фомин, 1994), гл. 6, «Графы-1», задача 11"
  url: "https://problems.ru/view_problem_details_new.php?id=30424"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30424.html"
---

## Statement

Sur un lac enchanté, il y a sept îles. De chaque île partent $1$, $3$ ou $5$ ponts. Un pont relie deux îles, ou bien une île à la rive du lac.

Est-il vrai qu'au moins un de ces ponts aboutit à la rive ?

## Hints

1. Et s'il n'y avait aucun pont vers la rive ? Que deviendrait le comptage des « bouts de pont » sur les îles ?
2. Compte les bouts de ponts qui touchent les îles : chaque pont entre deux îles en a deux, un pont vers la rive en a un seul.
3. Que dire de la somme de $7$ nombres impairs ?

## Solution

Comptons les « bouts de ponts » posés sur les îles, c'est-à-dire la somme des nombres de ponts partant de chaque île. Cette somme est celle de $7$ nombres impairs, donc elle est **impaire**.

D'autre part, un pont qui relie deux îles a **deux** bouts sur des îles ; un pont qui va à la rive n'en a qu'**un**. Si aucun pont n'allait à la rive, la somme serait le double du nombre de ponts, donc paire.

C'est contradictoire avec le fait qu'elle est impaire. Il y a donc au moins un pont vers la rive (et même un nombre impair de tels ponts).

**Conclusion :** oui, c'est vrai.
