---
id: "41807"
title: "Vingt-cinq cases coloriées à voisins impairs"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [parite, graphe, degre, lemme-des-poignees-de-main, quadrillage]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31075 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 7 ; Прасолов В.В., Задачи по планиметрии, гл. 23 «Делимость, инварианты, раскраски»"
  url: "https://problems.ru/view_problem_details_new.php?id=31075"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31075.html"
---

## Statement

Sur une feuille quadrillée, on a colorié $25$ cases. Deux cases sont **voisines** si elles ont un côté commun.

Peut-il arriver que chacune des $25$ cases coloriées ait un nombre **impair** de voisines coloriées ?

## Hints

1. Pour chaque case coloriée, compte ses voisines coloriées, puis additionne ces $25$ nombres.
2. Quand deux cases coloriées sont voisines, de combien cette paire fait-elle augmenter la somme ?
3. Que dire de la somme de $25$ nombres impairs ?

## Solution

Pour chaque case coloriée, comptons ses voisines coloriées, et additionnons les $25$ résultats. Une paire de cases coloriées voisines est comptée **deux fois** (une fois pour chacune des deux cases). La somme est donc le double du nombre de telles paires : elle est **paire**.

Mais si chacun des $25$ nombres était impair, leur somme serait impaire (un nombre impair de nombres impairs a une somme impaire).

**Conclusion :** non, c'est impossible.
