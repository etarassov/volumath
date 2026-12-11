---
id: "41528"
title: "Les restes des sommes partielles d'une permutation"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [principe-des-tiroirs, restes, somme, permutations, denombrement]
adapted_from: null
see_also: []
same_as: ["11635"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97855 ; Турнир городов, 6-й турнир (1984/85), осенний тур, основной вариант, 9-10 класс, задача 2 (автор Курляндчик Л.Д.)"
  url: "https://problems.ru/view_problem_details_new.php?id=97855"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97855.html"
---

## Statement

Les nombres $A_1, A_2, \ldots, A_{100}$ sont les nombres $1, 2, \ldots, 100$ rangés dans un ordre quelconque. On forme les cent nombres
$$B_1 = A_1,\quad B_2 = A_1 + A_2,\quad B_3 = A_1 + A_2 + A_3,\quad \ldots,\quad B_{100} = A_1 + A_2 + \cdots + A_{100}.$$
Montrer que, parmi les restes des divisions par $100$ des nombres $B_1, \ldots, B_{100}$, il y a au moins $11$ restes différents.

## Hints

1. Raisonner par l'absurde : supposer qu'il y ait au plus $10$ restes différents $r_1, \ldots, r_{10}$.
2. Écrire $A_k$ en fonction de $B_k$ et $B_{k-1}$. Quels restes peut avoir $A_k$ modulo $100$ ?
3. Combien de différences $r_i - r_j$ peut-on former avec $10$ restes ? Comparer avec le nombre de valeurs prises par $A_2, \ldots, A_{100}$.

## Solution

Supposons au contraire qu'il y ait **au plus dix** restes différents, notés $r_1, \ldots, r_t$ avec $t \leqslant 10$.

**Les restes des $A_k$.** Pour $k \geqslant 2$, on a $A_k = B_k - B_{k-1}$. Si $B_k$ a pour reste $r_i$ et $B_{k-1}$ a pour reste $r_j$, alors $A_k$ a le même reste modulo $100$ que $r_i - r_j$. Ce reste appartient donc à l'ensemble $S$ formé de $0$ (cas $i = j$) et de toutes les différences $r_i - r_j$ avec $i \neq j$, prises modulo $100$.

**Taille de $S$.** Il y a $t(t-1) \leqslant 90$ différences $r_i - r_j$ avec $i \neq j$, plus le $0$ : $S$ contient au plus $91$ restes modulo $100$.

**L'autre côté.** Les nombres $A_2, \ldots, A_{100}$ sont $99$ nombres *différents* de $\{1, \ldots, 100\}$, et deux nombres de cet ensemble n'ont jamais le même reste modulo $100$. Ces $99$ nombres ont donc $99$ restes différents, tous dans $S$ : $S$ contient au moins $99$ restes.

**Contradiction.** $99 \leqslant |S| \leqslant 91$ est faux. Il y a donc au moins $11$ restes différents.
