---
id: "41264"
title: "Termes distincts et termes impairs par les produits infinis"
grade: 12
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [partition, polynome, demonstration, produit]
adapted_from: null
see_also: ["41228", "41229"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61512 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 11 «Последовательности и ряды», § 3 «Производящие функции»"
  url: "https://problems.ru/view_problem_details_new.php?id=61512"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61512.html"
---

## Statement

On note $d(n)$ le nombre d'écritures de $n$ comme somme d'entiers strictement positifs **tous
différents**, et $l(n)$ le nombre d'écritures de $n$ comme somme d'entiers strictement positifs
**tous impairs** (sans tenir compte de l'ordre, et avec $d(0) = l(0) = 1$).

On travaille avec des produits infinis de polynômes : pour chaque entier $n$, seuls les
facteurs de degré au plus $n$ interviennent dans le coefficient de $x^n$.

1. Montrer que le coefficient de $x^n$ dans $(1 + x)(1 + x^2)(1 + x^3)\cdots$ est $d(n)$.
2. Montrer que le coefficient de $x^n$ dans
$\dfrac{1}{(1 - x)(1 - x^3)(1 - x^5)\cdots}$ est $l(n)$.
3. En déduire que $d(n) = l(n)$ pour tout $n$.

## Hints

1. Pour la question 1, en développant le produit, de chaque facteur $(1 + x^k)$ on choisit soit $1$, soit $x^k$. À quoi correspond un choix ?
2. Pour la question 2, on écrit chaque fraction $\frac{1}{1 - x^{k}} = 1 + x^k + x^{2k} + \cdots$ et on choisit un terme dans chacune.
3. Pour la question 3, écris $1 + x^k = \dfrac{1 - x^{2k}}{1 - x^k}$.

## Solution

**1.** En développant $(1 + x)(1 + x^2)(1 + x^3)\cdots$, on obtient la somme de tous les produits où l'on
choisit, pour chaque $k$, soit $1$, soit $x^k$. Choisir $x^k$ pour les entiers $k$ d'un ensemble $S$ donne
$x^{\sum_{k \in S} k}$. Le coefficient de $x^n$ est donc le nombre d'ensembles $S$ d'entiers $\geq 1$ de somme $n$, c'est-à-dire le nombre
d'écritures de $n$ en termes tous différents : $d(n)$.

**2.** Pour chaque entier impair $m$, on a $\dfrac{1}{1 - x^m} = 1 + x^m + x^{2m} + x^{3m} + \cdots$. En
développant le produit, on choisit pour chaque impair $m$ un terme $x^{j_m m}$ ($j_m \geq 0$ entier),
et le produit vaut $x^{\sum j_m m}$. Le coefficient de $x^n$ est le nombre de familles $(j_m)$ telles que
$\sum j_m m = n$, c'est-à-dire le nombre d'écritures de $n$ comme somme où l'entier impair $m$ apparaît
$j_m$ fois : $l(n)$.

**3.** Pour tout $k \geq 1$, $1 + x^k = \dfrac{1 - x^{2k}}{1 - x^k}$. Donc
$$\prod_{k \geq 1} (1 + x^k) = \frac{(1 - x^2)(1 - x^4)(1 - x^6)\cdots}{(1 - x)(1 - x^2)(1 - x^3)(1 - x^4)\cdots} .$$
Au dénominateur figurent tous les facteurs $1 - x^k$, donc en particulier tous les facteurs
$1 - x^{2k}$ de rang pair, qui se simplifient avec ceux du numérateur. Il reste
$$\prod_{k \geq 1}(1 + x^k) = \frac{1}{(1 - x)(1 - x^3)(1 - x^5)\cdots} .$$
Les deux séries ont les mêmes coefficients : d'après les questions 1 et 2, $d(n) = l(n)$ pour tout $n$.

**$d(n) = l(n)$ pour tout $n \geq 0$.**

## Going further

Retrouve $d(6) = l(6) = 4$ en développant. L'exercice 41229 démontre la même égalité par une
correspondance directe entre les écritures, sans produits infinis.
