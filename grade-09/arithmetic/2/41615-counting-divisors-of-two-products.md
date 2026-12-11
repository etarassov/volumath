---
id: "41615"
title: "Compter les diviseurs de 2 × 3 × 5 × 7 × 11 et de 2² × 3³ × 5⁵ × 7⁷ × 11¹¹"
grade: 9
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [nombre-de-diviseurs, diviseurs, decomposition-en-facteurs-premiers, principe-multiplicatif]
adapted_from: null
see_also: ["41604", "41616"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60535 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 3, § 3 «Мультипликативные функции», задача 03.083"
  url: "https://problems.ru/view_problem_details_new.php?id=60535"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60535.html"
---

## Statement

Combien de diviseurs positifs ont les nombres suivants ?

1. $2 \times 3 \times 5 \times 7 \times 11$
2. $2^2 \times 3^3 \times 5^5 \times 7^7 \times 11^{11}$

## Hints

1. Un diviseur de $2 \times 3 \times 5 \times 7 \times 11$ ne peut contenir que ces nombres
   premiers. Pour chacun d'eux, quelles sont les possibilités ?
2. Dans la question 2, un diviseur s'écrit $2^a \times 3^b \times 5^c \times 7^d \times 11^e$.
   Entre quelles valeurs peut varier chaque exposant ?

## Solution

**1.** D'après l'unicité de la décomposition en facteurs premiers, un diviseur de
$N = 2 \times 3 \times 5 \times 7 \times 11$ est un produit de certains de ces cinq nombres
premiers, chacun au plus une fois. Pour chaque nombre premier, il y a $2$ possibilités : il est
dans le diviseur ou il n'y est pas. Les choix sont indépendants, d'où

$$2^5 = 32 \text{ diviseurs}$$

(y compris $1$, quand on ne prend aucun facteur, et $N$ lui-même).

**2.** Un diviseur de $M = 2^2 \times 3^3 \times 5^5 \times 7^7 \times 11^{11}$ s'écrit de
façon unique $2^a \times 3^b \times 5^c \times 7^d \times 11^e$ avec

$$0 \leq a \leq 2, \quad 0 \leq b \leq 3, \quad 0 \leq c \leq 5, \quad 0 \leq d \leq 7, \quad 0 \leq e \leq 11 .$$

L'exposant $a$ a $3$ valeurs possibles, $b$ en a $4$, $c$ en a $6$, $d$ en a $8$ et $e$ en a
$12$. Le nombre de diviseurs est donc

$$3 \times 4 \times 6 \times 8 \times 12 = 6\,912 .$$

**Réponses : $32$ diviseurs, puis $6\,912$ diviseurs.**

## Going further

En général, un nombre $p_1^{a_1} \times p_2^{a_2} \times \cdots \times p_s^{a_s}$ a
$(a_1 + 1)(a_2 + 1) \cdots (a_s + 1)$ diviseurs. Quel est le plus petit nombre qui a
exactement $12$ diviseurs ?
