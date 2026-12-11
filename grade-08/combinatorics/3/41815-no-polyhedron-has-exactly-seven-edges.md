---
id: "41815"
title: "Un polyèdre à sept arêtes n'existe pas"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [polyedre, graphe, degre, denombrement, raisonnement-par-l-absurde, minoration]
adapted_from: null
see_also: ["17829"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35765 ; сайт (без указания источника)"
  url: "https://problems.ru/view_problem_details_new.php?id=35765"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35765.html"
---

## Statement

Démontrer qu'il n'existe aucun polyèdre qui ait exactement $7$ arêtes.

## Hints

1. Combien d'arêtes partent au minimum de chaque sommet d'un polyèdre ?
2. Un polyèdre a au moins $4$ sommets. Compte les arêtes, sommet par sommet, pour minorer leur nombre quand il y a $5$ sommets ou plus.
3. Si le polyèdre a exactement $4$ sommets, combien d'arêtes peut-il y avoir au plus ?

## Solution

Soit $S$ le nombre de sommets d'un polyèdre. Un polyèdre a au moins $4$ sommets : les sommets d'une face sont dans un même plan, et il y en a au moins un autre en dehors de ce plan.

En chaque sommet se rencontrent **au moins trois faces**, donc au moins **trois arêtes** y aboutissent. Si l'on additionne, sommet par sommet, le nombre d'arêtes qui y aboutissent, on obtient au moins $3S$. Chaque arête a deux extrémités : elle est comptée deux fois. Le nombre d'arêtes $A$ vérifie donc
$$2A \geqslant 3S.$$

- Si $S \geqslant 5$ : $A \geqslant \dfrac{3 \times 5}{2} = 7{,}5$, donc $A \geqslant 8$.
- Si $S = 4$ : deux sommets sont reliés par au plus une arête, et il y a $6$ paires de sommets, donc $A \leqslant 6$.

Dans les deux cas, $A \neq 7$.

**Conclusion :** aucun polyèdre n'a exactement $7$ arêtes.
