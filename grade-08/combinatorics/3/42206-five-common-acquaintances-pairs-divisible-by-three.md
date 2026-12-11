---
id: "42206"
title: "Cinq connaissances communes : le nombre de paires de connaissances est un multiple de 3"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [double-comptage, graphe, divisibilite, triangle]
adapted_from: null
see_also: ["41521", "41535"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35438 ; источник не указан на странице задачи"
  url: "https://problems.ru/view_problem_details_new.php?id=35438"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35438.html"
---
## Statement

Dans un groupe de personnes, deux personnes quelconques ont exactement cinq connaissances communes. (La connaissance est réciproque.)

Montrer que le nombre de paires de personnes qui se connaissent est un multiple de $3$.

## Hints

1. Appelle $P$ le nombre de paires de personnes qui se connaissent. Pour une telle paire $\{A, B\}$, combien de personnes $C$ connaissent à la fois $A$ et $B$ ?
2. Un trio de personnes qui se connaissent deux à deux contient combien de paires de personnes qui se connaissent ?
3. Compte de deux façons les couples formés d'une paire de personnes qui se connaissent et d'un trio qui la contient. Tu obtiens une égalité entre $5P$ et un multiple de $3$.

## Solution

Notons $P$ le nombre de paires de personnes qui se connaissent, et $T$ le nombre de **trios** : groupes de trois personnes qui se connaissent deux à deux.

Comptons de deux façons les « associations » d'une paire de connaissances et d'un trio qui la contient.

**Première façon : on part des paires.** Soit $\{A, B\}$ une paire de personnes qui se connaissent. Par hypothèse, $A$ et $B$ ont exactement cinq connaissances communes $C$, et chacune forme avec eux un trio. Chaque paire de connaissances appartient donc à exactement $5$ trios. Il y a $5P$ associations.

**Seconde façon : on part des trios.** Un trio $\{A, B, C\}$ contient trois paires de connaissances : $\{A,B\}$, $\{B,C\}$ et $\{A,C\}$. Il y a donc $3T$ associations.

Les deux comptages donnent $5P = 3T$. Le nombre $5P$ est donc multiple de $3$. Alors $2P = 5P - 3P$ est aussi multiple de $3$, et $P = 3P - 2P$ l'est encore.

**Conclusion.** Le nombre de paires de personnes qui se connaissent est un multiple de $3$.
