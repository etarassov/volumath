---
id: "41228"
title: "Compter les partitions avec un produit de polynômes"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [partition, polynome, developpement, bijection]
adapted_from: null
see_also: ["41224", "41229", "41216", "41264"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61509 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11, § 3 «Производящие функции», задача 11.82"
  url: "https://problems.ru/view_problem_details_new.php?id=61509"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61509.html"
---

## Statement

On note $p(n)$ le nombre d'écritures de l'entier $n \geq 1$ comme somme d'entiers strictement
positifs, sans tenir compte de l'ordre. Par exemple $p(4) = 5$ :
$4 = 3 + 1 = 2 + 2 = 2 + 1 + 1 = 1 + 1 + 1 + 1$.

Soit $n \geq 1$ fixé. Pour chaque entier $k$ de $1$ à $n$, on pose

$$Q_k(x) = 1 + x^k + x^{2k} + x^{3k} + \cdots ,$$

où l'on s'arrête au dernier terme $x^{jk}$ tel que $jk \leq n$.

1. Montrer que $p(n)$ est le coefficient de $x^n$ dans le développement du produit $Q_1(x) Q_2(x) \cdots Q_n(x)$.
2. Retrouver ainsi $p(5) = 7$ en développant $Q_1 Q_2 Q_3 Q_4 Q_5$ jusqu'au degré $5$.

## Hints

1. Dans une écriture de $n$, note $j_1$ le nombre de termes égaux à $1$, $j_2$ le nombre de termes égaux à $2$, etc. L'écriture est entièrement décrite par ces nombres. Quelle relation vérifient-ils ?
2. En développant le produit, un terme s'obtient en choisissant $x^{j_1 \cdot 1}$ dans $Q_1$, $x^{j_2 \cdot 2}$ dans $Q_2$, etc. Quand ce terme vaut-il $x^n$ ?
3. Pour la question 2, on peut ignorer tous les termes de degré plus grand que $5$ à chaque étape.

## Solution

**1.** Une écriture de $n$ sans tenir compte de l'ordre est entièrement décrite par les nombres
$j_1, j_2, \ldots, j_n$ de termes égaux à $1$, à $2$, …, à $n$. Ce sont des entiers positifs ou nuls
tels que

$$1 \cdot j_1 + 2 \cdot j_2 + \cdots + n \cdot j_n = n . \qquad (\star)$$

Inversement, toute solution de $(\star)$ en entiers positifs ou nuls décrit une écriture de $n$.
Donc $p(n)$ est le nombre de solutions de $(\star)$.

Développons maintenant le produit $Q_1 Q_2 \cdots Q_n$. On obtient la somme de tous les produits
$x^{1 \cdot j_1} \times x^{2 \cdot j_2} \times \cdots \times x^{n \cdot j_n}$, où l'on choisit un terme
$x^{k j_k}$ dans chaque facteur $Q_k$, avec $k j_k \leq n$. Ce produit vaut
$x^{j_1 + 2 j_2 + \cdots + n j_n}$. Il vaut $x^n$ exactement quand $(j_1, \ldots, j_n)$ vérifie
$(\star)$, et toute solution de $(\star)$ vérifie automatiquement $k j_k \leq n$, donc apparaît.
Le coefficient de $x^n$ est donc le nombre de solutions de $(\star)$, c'est-à-dire $p(n)$.

**2.** Développons en ne gardant que les termes de degré au plus $5$ :

- $Q_1 Q_2 = (1 + x + x^2 + x^3 + x^4 + x^5)(1 + x^2 + x^4)$ donne $1 + x + 2x^2 + 2x^3 + 3x^4 + 3x^5 + \cdots$ ;
- multiplier par $Q_3 = 1 + x^3$ donne $1 + x + 2x^2 + 3x^3 + 4x^4 + 5x^5 + \cdots$ ;
- multiplier par $Q_4 = 1 + x^4$ donne $1 + x + 2x^2 + 3x^3 + 5x^4 + 6x^5 + \cdots$ ;
- multiplier par $Q_5 = 1 + x^5$ donne $1 + x + 2x^2 + 3x^3 + 5x^4 + 7x^5 + \cdots$.

Le coefficient de $x^5$ vaut bien $7 = p(5)$. Au passage, on lit aussi $p(1) = 1$, $p(2) = 2$,
$p(3) = 3$ et $p(4) = 5$.

**Conclusion : $p(n)$ est le coefficient de $x^n$ dans $Q_1 Q_2 \cdots Q_n$.**

## Going further

Comment modifier les facteurs pour compter les écritures de $n$ en termes **tous différents** ?
En termes **tous impairs** ? Comparer les coefficients obtenus pour $n = 6$ (voir l'exercice 41229).
