---
id: "41616"
title: "Le nombre et la somme des diviseurs"
grade: 11
theme: arithmetic
difficulty: 3
duration_min: 30
tags: [nombre-de-diviseurs, diviseurs, decomposition-en-facteurs-premiers, suite-geometrique, principe-multiplicatif]
adapted_from: null
see_also: ["41615"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60537 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 3, § 3 «Мультипликативные функции», задача 03.085"
  url: "https://problems.ru/view_problem_details_new.php?id=60537"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60537.html"
---

## Statement

Soit $n$ un entier au moins égal à $2$, dont la décomposition en facteurs premiers est

$$n = p_1^{a_1} \times p_2^{a_2} \times \cdots \times p_s^{a_s} ,$$

où $p_1, \ldots, p_s$ sont des nombres premiers distincts et $a_1, \ldots, a_s$ des entiers au
moins égaux à $1$. On note $\tau(n)$ le nombre de diviseurs positifs de $n$, et $\sigma(n)$ leur
somme.

1. Démontrer que $\tau(n) = (a_1 + 1)(a_2 + 1) \cdots (a_s + 1)$.
2. Démontrer que
   $$\sigma(n) = \frac{p_1^{a_1+1} - 1}{p_1 - 1} \times \frac{p_2^{a_2+1} - 1}{p_2 - 1} \times \cdots \times \frac{p_s^{a_s+1} - 1}{p_s - 1} .$$
3. Application : calculer $\tau(360)$ et $\sigma(360)$.

## Hints

1. Un diviseur de $n$ s'écrit $p_1^{b_1} \times \cdots \times p_s^{b_s}$. Quelles valeurs
   peut prendre chaque $b_i$ ?
2. Pour la somme, développe le produit
   $(1 + p_1 + p_1^2 + \cdots + p_1^{a_1}) \times \cdots \times (1 + p_s + \cdots + p_s^{a_s})$.
   Que représentent les termes obtenus ?
3. Chaque parenthèse est la somme des termes d'une suite géométrique.

## Solution

**1.** Par unicité de la décomposition en facteurs premiers, les diviseurs positifs de $n$
sont exactement les nombres

$$p_1^{b_1} \times p_2^{b_2} \times \cdots \times p_s^{b_s} \quad \text{avec } 0 \leq b_i \leq a_i \text{ pour chaque } i,$$

et deux choix différents des exposants donnent deux diviseurs différents. L'exposant $b_i$ a
$a_i + 1$ valeurs possibles, indépendamment des autres. Donc
$\tau(n) = (a_1 + 1)(a_2 + 1) \cdots (a_s + 1)$.

**2.** Considérons le produit

$$P = (1 + p_1 + \cdots + p_1^{a_1}) \times (1 + p_2 + \cdots + p_2^{a_2}) \times \cdots \times (1 + p_s + \cdots + p_s^{a_s}) .$$

En le développant, on choisit un terme dans chaque parenthèse, $p_1^{b_1}$ dans la première,
$p_2^{b_2}$ dans la deuxième, etc., on les multiplie, et on additionne tous les produits
obtenus. Chaque produit $p_1^{b_1} \cdots p_s^{b_s}$ avec $0 \leq b_i \leq a_i$ apparaît
exactement une fois. D'après la question 1, ce sont exactement les diviseurs de $n$, chacun une
fois : donc $P = \sigma(n)$.

Il reste à calculer chaque parenthèse. C'est la somme des $a_i + 1$ premiers termes de la suite
géométrique de premier terme $1$ et de raison $p_i \neq 1$ :

$$1 + p_i + p_i^2 + \cdots + p_i^{a_i} = \frac{p_i^{a_i+1} - 1}{p_i - 1} ,$$

ce qui donne la formule annoncée.

**3.** $360 = 2^3 \times 3^2 \times 5$. Donc

$$\tau(360) = 4 \times 3 \times 2 = 24 ,$$

$$\sigma(360) = (1 + 2 + 4 + 8)(1 + 3 + 9)(1 + 5) = 15 \times 13 \times 6 = 1\,170 .$$

**Réponses : $360$ a $24$ diviseurs, dont la somme vaut $1\,170$.**

## Going further

Le nombre $28 = 2^2 \times 7$ vérifie $\sigma(28) = 7 \times 8 = 56 = 2 \times 28$ : la somme
de ses diviseurs autres que lui-même vaut $28$. On dit qu'il est **parfait**. Montrer que si
$2^{k+1} - 1$ est premier, alors $2^k(2^{k+1} - 1)$ est parfait.
