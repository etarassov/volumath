---
id: "41653"
title: "Cent un nombres en rang : on en garde onze rangés dans l'ordre"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [principe-des-tiroirs, tiroirs, sous-suites, ordre, demonstration]
adapted_from: null
see_also: []
same_as: ["8864"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 77915 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 2, задача 02.026 ; Московская математическая олимпиада. Cas particulier n = 10 du problème 8864"
  url: "https://problems.ru/view_problem_details_new.php?id=77915"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/77915.html"
---

## Statement

Les nombres $1, 2, 3, \ldots, 101$ sont écrits à la suite dans un ordre quelconque.

Montrer qu'on peut en effacer $90$ de façon que les $11$ nombres restants soient rangés dans l'ordre croissant ou dans l'ordre décroissant (en lisant de gauche à droite).

## Hints

1. Il s'agit de trouver $11$ nombres, pas nécessairement voisins, qui vont tous « dans le même sens ».
2. À chaque nombre de la liste, associez deux entiers : la longueur de la plus longue suite croissante qui finit par lui, et celle de la plus longue suite décroissante qui finit par lui.
3. Que peut-on dire de deux nombres de la liste qui ont les deux mêmes entiers associés ?
4. Combien y a-t-il de couples possibles si ces deux entiers sont tous les deux au plus $10$ ?

## Solution

Pour chaque nombre $x$ de la liste, notons

- $a(x)$ la longueur de la plus longue suite **croissante** (de nombres pas forcément voisins, lus de gauche à droite) qui se termine par $x$ ;
- $d(x)$ la longueur de la plus longue suite **décroissante** qui se termine par $x$.

**Deux nombres différents ont des couples $(a, d)$ différents.** Soient $x$ placé avant $y$ dans la liste. Si $x < y$, on peut ajouter $y$ à la fin d'une plus longue suite croissante qui se termine par $x$ : donc $a(y) \geq a(x) + 1$, et $a(y) \neq a(x)$. Si $x > y$, on obtient de même $d(y) \geq d(x) + 1$. Dans les deux cas, les couples $(a(x), d(x))$ et $(a(y), d(y))$ diffèrent.

**Conclusion.** Raisonnons par l'absurde : supposons qu'il n'existe aucune suite monotone de $11$ nombres. Alors $1 \leq a(x) \leq 10$ et $1 \leq d(x) \leq 10$ pour tout $x$, ce qui laisse au plus $10 \times 10 = 100$ couples $(a, d)$ possibles. Mais il y a $101$ nombres, de couples tous différents : contradiction.

Il existe donc un nombre $x$ avec $a(x) \geq 11$ ou $d(x) \geq 11$ : on garde onze nombres d'une telle suite croissante ou décroissante, et on efface les $90$ autres. $\square$
