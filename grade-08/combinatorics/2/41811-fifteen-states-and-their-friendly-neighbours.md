---
id: "41811"
title: "Quinze États et leurs voisins amis"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [parite, graphe, degre, lemme-des-poignees-de-main]
adapted_from: null
see_also: ["41901", "4215"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32117 ; Турнир Ломоносова, 1990 (13-й), задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=32117"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32117.html"
---

## Statement

Sur une île, il y a $15$ États. Deux États sont **voisins** s'ils ont un morceau de frontière commune. Chaque État a au moins un voisin ami, et l'amitié est réciproque.

Démontrer qu'il existe un État qui a un nombre **pair** de voisins amis.

## Hints

1. Raisonne par l'absurde : suppose que chaque État ait un nombre impair de voisins amis.
2. Additionne les nombres de voisins amis des $15$ États.

## Solution

Supposons que chaque État ait un nombre **impair** de voisins amis. Additionnons ces $15$ nombres : c'est une somme de $15$ nombres impairs, donc elle est **impaire**.

Mais chaque amitié entre deux États est comptée deux fois dans cette somme (une fois pour chacun des deux États) : la somme est paire. Contradiction.

**Conclusion :** au moins un État a un nombre pair de voisins amis. (Comme chaque État a au moins un voisin ami, ce nombre est au moins égal à $2$.)
