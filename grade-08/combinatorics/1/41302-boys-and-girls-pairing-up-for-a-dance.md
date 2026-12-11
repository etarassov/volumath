---
id: "41302"
title: "N garçons, N filles et des couples de danseurs"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, permutations, factorielle, bijection, reformulation]
adapted_from: null
see_also: ["41301", "41258"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30346 ; Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки», Киров, 1994, гл. 3, задача 037"
  url: "https://problems.ru/view_problem_details_new.php?id=30346"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30346.html"
---

## Statement

À une soirée dansante, il y a $N$ garçons et $N$ filles. Pour la prochaine danse, chaque garçon
doit danser avec une fille, et chaque fille avec un garçon.

De combien de façons peut-on former les $N$ couples ?

## Hints

1. Essaie d'abord avec $N = 2$, puis $N = 3$, en faisant la liste.
2. Range les garçons dans un ordre fixé, par exemple par ordre alphabétique. Former les couples,
   c'est alors écrire à côté de chaque garçon le nom de sa cavalière.
3. Tu obtiens ainsi une liste des $N$ filles dans un certain ordre. Combien y a-t-il de telles
   listes ?

## Solution

Rangeons les garçons une fois pour toutes, par exemple par ordre alphabétique :
$G_1, G_2, \ldots, G_N$.

Former les couples revient à dire quelle fille danse avec $G_1$, laquelle avec $G_2$, et ainsi
de suite.

- La cavalière de $G_1$ peut être n'importe laquelle des $N$ filles.
- Celle de $G_2$ est l'une des $N - 1$ filles restantes.
- Celle de $G_3$ est l'une des $N - 2$ filles restantes, et ainsi de suite jusqu'à $G_N$, pour
  qui il ne reste qu'une fille.

Par le principe multiplicatif, le nombre de façons est

$$N \times (N-1) \times \cdots \times 2 \times 1 = N!.$$

Autrement dit, former les couples, c'est écrire la liste des filles dans un certain ordre (la
$k$-ième de la liste danse avec $G_k$) : c'est une permutation des $N$ filles.

**On peut former les couples de $N!$ façons.** Par exemple $2$ façons pour $N = 2$, $6$ pour
$N = 3$, $24$ pour $N = 4$.
