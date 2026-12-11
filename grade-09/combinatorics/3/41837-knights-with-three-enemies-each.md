---
id: "41837"
title: "Des chevaliers, trois ennemis chacun"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, degre, parite, raisonnement-par-l-absurde, denombrement, construction]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64490 ; Московская математическая регата, 2013/14, 11 класс, задача 11.4.3"
  url: "https://problems.ru/view_problem_details_new.php?id=64490"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/64490.html"
---

## Statement

Parmi $n$ chevaliers, deux quelconques sont soit amis, soit ennemis. Chaque chevalier a **exactement trois ennemis**, et **les ennemis de ses amis sont aussi ses ennemis**.

Pour quelles valeurs de $n$ est-ce possible ?

## Hints

1. Combien d'amis un chevalier peut-il avoir ? Suppose qu'il en ait trois, et regarde l'un de ses ennemis.
2. En déduire une borne supérieure sur $n$.
3. Compte les « bouts d'inimitié » pour montrer que $n$ est pair, puis construis des exemples.

## Solution

**Chaque chevalier a au plus deux amis.** Supposons qu'un chevalier $X$ ait au moins trois amis $F_1, F_2, F_3$. Prenons un ennemi $E$ de $X$ (il en a trois). Les ennemis de $X$ sont aussi des ennemis des amis de $X$ (car $X$ est l'ami de ses amis, et « les ennemis de ses amis sont ses ennemis », appliqué à $F_i$ qui a $X$ pour ami). Ainsi $E$ est ennemi de $F_1$, $F_2$, $F_3$ et de $X$ : $E$ aurait au moins quatre ennemis, contre trois d'après l'énoncé. Contradiction.

**Borne sur $n$.** Chaque chevalier a trois ennemis et au plus deux amis, donc il y a au plus $3 + 2 + 1 = 6$ chevaliers au total : $n \leqslant 6$. Il y en a au moins $4$ (un chevalier et ses trois ennemis).

**$n$ est pair.** Comptons les « bouts d'inimitié » : chaque chevalier a $3$ ennemis, donc il y en a $3n$. Chaque inimitié a deux bouts, donc $3n$ est pair, donc $n$ est pair. Donc $n = 4$ ou $n = 6$.

**Exemples.**

- $n = 4$ : les quatre chevaliers sont ennemis deux à deux. Chacun a trois ennemis et aucun ami, la deuxième condition est vide.
- $n = 6$ : partageons les chevaliers en deux groupes de trois. Dans un groupe, tous sont amis ; entre les deux groupes, tous sont ennemis. Chacun a trois ennemis (l'autre groupe) ; les amis d'un chevalier sont dans son groupe et ont pour ennemis l'autre groupe, qui sont aussi ses ennemis.

**Conclusion :** $n = 4$ ou $n = 6$.
