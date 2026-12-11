---
id: "41208"
title: "Les passagers du train"
grade: 12
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, combinaisons-avec-repetition, reformulation]
adapted_from: null
see_also: ["41217", "41205", "41223"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30725 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 39"
  url: "https://problems.ru/view_problem_details_new.php?id=30725"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30725.html"
---

## Statement

Un train transporte $m$ passagers et doit encore faire $n$ arrêts. Chaque passager descend à l'un
de ces arrêts.

1. De combien de façons les passagers peuvent-ils descendre ?
2. Même question si l'on ne s'intéresse qu'au **nombre** de passagers qui descendent à chaque
   arrêt.

## Hints

1. Dans la question 1, les passagers sont des personnes différentes. Chacun a combien de choix ?
2. Dans la question 2, les passagers deviennent indiscernables : on ne regarde que $n$ nombres positifs ou nuls. Quelle est leur somme ?
3. Reconnais le rangement de boules identiques dans des boîtes numérotées.

## Solution

**1.** Chacun des $m$ passagers choisit son arrêt parmi les $n$, indépendamment des autres. Par
le principe multiplicatif, il y a

$$n \times n \times \cdots \times n = n^m$$

façons.

**2.** On ne retient que les nombres $x_1, \ldots, x_n$ de passagers descendus à chaque arrêt.
Ce sont des entiers positifs ou nuls de somme $m$. Cela revient à ranger $m$ boules identiques
dans $n$ boîtes numérotées, les boîtes pouvant rester vides : on aligne $m$ boules et $n - 1$
barres, et l'on choisit la place des barres. Il y a

$$\binom{m+n-1}{n-1}$$

façons.

**Réponses : $n^m$ façons ; $\binom{m+n-1}{n-1}$ si l'on ne compte que les effectifs.**
