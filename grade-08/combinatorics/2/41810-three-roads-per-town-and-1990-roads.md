---
id: "41810"
title: "Trois routes par ville et 1990 routes"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [parite, graphe, degre, double-comptage, divisibilite]
adapted_from: null
see_also: ["4214", "41813", "41814"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31081 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 13"
  url: "https://problems.ru/view_problem_details_new.php?id=31081"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31081.html"
---

## Statement

Dans un pays, de chaque ville partent exactement trois routes. Une route relie deux villes.

Peut-il y avoir en tout $1990$ routes ?

## Hints

1. Combien de « bouts de route » y a-t-il dans les villes, si l'on compte ville par ville ?
2. Compte les mêmes bouts de route en comptant route par route.

## Solution

Notons $n$ le nombre de villes. En comptant ville par ville, il y a $3n$ bouts de route. En comptant route par route, il y en a $2 \times 1990 = 3980$ (chaque route a deux bouts).

On aurait donc $3n = 3980$. Or $3980$ n'est pas un multiple de $3$ (la somme de ses chiffres est $20$). C'est impossible.

**Conclusion :** non, il ne peut pas y avoir $1990$ routes.
