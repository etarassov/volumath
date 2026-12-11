---
id: "41417"
title: "Échanger trois livres contre trois"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30690 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=30690"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30690.html"
---

## Statement

Lina possède $6$ livres de mathématiques, tous différents, et Hugo en possède $8$, eux aussi tous différents. Ils décident d'échanger trois livres de Lina contre trois livres de Hugo.

De combien de façons peuvent-ils faire cet échange ?

## Hints

1. Un échange est déterminé par deux choix indépendants : lesquels.
2. Combien de façons de choisir $3$ livres parmi $6$ ? parmi $8$ ? Compte d'abord avec l'ordre, puis divise.

## Solution

Un échange est déterminé par le groupe de $3$ livres que donne Lina et le groupe de $3$ livres que donne Hugo, et ces deux choix sont indépendants.

**Côté Lina.** Avec l'ordre, $6 \times 5 \times 4 = 120$ façons ; chaque groupe de $3$ est compté $6$ fois. Il y a donc $\frac{120}{6} = 20$ groupes.

**Côté Hugo.** De même, $\frac{8 \times 7 \times 6}{6} = 56$ groupes.

Par la règle du produit, le nombre d'échanges est
$$20 \times 56 = 1120.$$

**Il y a $1120$ échanges possibles.**
