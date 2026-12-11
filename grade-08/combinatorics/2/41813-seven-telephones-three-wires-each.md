---
id: "41813"
title: "Sept téléphones, trois fils chacun"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [parite, graphe, degre, double-comptage]
adapted_from: null
see_also: ["41810", "41802"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32991 ; Кружок ВМШ 57 школы, 8 класс, 1997/98, занятие 9 «Графы», задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=32991"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32991.html"
---

## Statement

Peut-on relier $7$ téléphones par des fils de façon que chaque téléphone soit relié à exactement $3$ autres ? (Un fil relie deux téléphones.)

## Hints

1. Compte les bouts de fil qui sont branchés sur les téléphones.
2. Chaque fil a deux bouts.

## Solution

Si c'était possible, il y aurait $7 \times 3 = 21$ bouts de fil branchés sur les téléphones. Mais chaque fil a exactement deux bouts : le nombre de bouts est pair. Or $21$ est impair.

**Conclusion :** non, c'est impossible.
