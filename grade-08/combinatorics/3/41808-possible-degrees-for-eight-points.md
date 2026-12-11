---
id: "41808"
title: "Des degrés possibles ou non pour huit points"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, degre, parite, lemme-des-poignees-de-main, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41901", "41840"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31076 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 8"
  url: "https://problems.ru/view_problem_details_new.php?id=31076"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31076.html"
---

## Statement

On dessine $8$ points et l'on relie certains couples de points par un trait (au plus un trait entre deux points donnés). Le **degré** d'un point est le nombre de traits qui en partent.

Peut-on dessiner de tels points et traits pour que les degrés des $8$ points soient :

a) $8, 6, 5, 4, 4, 3, 2, 2$ ?

b) $7, 7, 6, 5, 4, 2, 2, 1$ ?

c) $6, 6, 6, 5, 5, 3, 2, 2$ ?

## Hints

1. a) Un point peut être relié à combien d'autres points au maximum ?
2. b) Un point de degré $7$ est relié à tous les autres. Que dire du point de degré $1$ ?
3. c) Additionne les degrés.

## Solution

a) Il n'y a que $8$ points : un point ne peut être relié qu'aux $7$ autres. Un degré $8$ est impossible. **Non.**

b) Il y a deux points de degré $7$ ; chacun est relié à **tous** les autres. Alors tout autre point est relié à ces deux points, donc son degré est au moins $2$. Mais il y a un point de degré $1$ : contradiction. **Non.**

c) La somme des degrés est le double du nombre de traits (chaque trait a deux bouts), donc elle est paire. Or
$$6 + 6 + 6 + 5 + 5 + 3 + 2 + 2 = 35$$
est impair. **Non.**

**Conclusion :** aucune des trois listes n'est possible.
