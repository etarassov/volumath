---
id: "41570"
title: "Les diviseurs de pq, p²q, p²q² et pᵐqⁿ"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, diviseurs, nombres-premiers]
adapted_from: null
see_also: ["22039"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30358 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, глава 4 «Делимость и остатки», задача 001"
  url: "https://problems.ru/view_problem_details_new.php?id=30358"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30358.html"
---

## Statement

Soient $p$ et $q$ deux nombres premiers différents. Combien de diviseurs (positifs) a le nombre

a) $pq$ ;

b) $p^2 q$ ;

c) $p^2 q^2$ ;

d) $p^m q^n$, où $m$ et $n$ sont des entiers naturels ?

## Hints

1. Fais un essai avec $p = 2$ et $q = 3$ : écris tous les diviseurs de $6$, de $12$ et de $36$.
2. Un diviseur de $p^m q^n$ ne peut contenir aucun autre facteur premier que $p$ et $q$. Il s'écrit donc $p^k q^l$. Quelles valeurs peuvent prendre $k$ et $l$ ?
3. Le choix de $k$ et le choix de $l$ sont indépendants.

## Solution

On traite directement le cas général d), puis on l'applique aux trois premiers.

**Forme d'un diviseur.** Soit $d$ un diviseur de $N = p^m q^n$. Tout nombre premier qui divise $d$ divise aussi $N$, donc c'est $p$ ou $q$. Ainsi $d = p^k q^l$ avec des entiers $k \geq 0$ et $l \geq 0$. De plus $k \leq m$, sinon $p^k$ ne pourrait pas diviser $N$, et de même $l \leq n$.

Inversement, pour tout $k$ de $0$ à $m$ et tout $l$ de $0$ à $n$, le nombre $p^k q^l$ divise bien $N$, puisque $N = p^k q^l \times p^{m-k} q^{n-l}$.

Enfin, deux choix différents de $(k, l)$ donnent deux diviseurs différents, car la décomposition d'un entier en facteurs premiers est unique.

**Compter.** L'exposant $k$ peut prendre $m + 1$ valeurs ($0, 1, \ldots, m$) et l'exposant $l$ peut prendre $n + 1$ valeurs. Chaque valeur de $k$ se combine avec chaque valeur de $l$, donc $N$ a $(m + 1)(n + 1)$ diviseurs.

**Les cas particuliers.**

a) $pq$ : $m = n = 1$, donc $2 \times 2 = 4$ diviseurs : $1$, $p$, $q$, $pq$.

b) $p^2 q$ : $m = 2$, $n = 1$, donc $3 \times 2 = 6$ diviseurs.

c) $p^2 q^2$ : $m = n = 2$, donc $3 \times 3 = 9$ diviseurs.

**Réponse.** a) $4$ ; b) $6$ ; c) $9$ ; d) $(m + 1)(n + 1)$.

## Going further

Avec $p = 2$ et $q = 3$, on peut ranger les diviseurs de $2^2 \times 3^2 = 36$ dans un tableau à $3$ lignes (les puissances de $2$ : $1, 2, 4$) et $3$ colonnes (les puissances de $3$ : $1, 3, 9$). Chaque case contient le produit de sa ligne et de sa colonne, et on obtient les $9$ diviseurs $1, 3, 9, 2, 6, 18, 4, 12, 36$.

La même idée marche avec trois nombres premiers ou plus : le nombre de diviseurs de $p_1^{a_1} \cdots p_r^{a_r}$ est $(a_1 + 1)(a_2 + 1) \cdots (a_r + 1)$.
