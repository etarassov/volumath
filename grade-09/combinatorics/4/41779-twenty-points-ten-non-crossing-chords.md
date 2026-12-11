---
id: "41779"
title: "Dix cordes qui ne se coupent pas entre vingt points"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, recurrence, catalan, cercle]
adapted_from: null
see_also: []
same_as: ["5202"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 77913 ; Московская математическая олимпиада, 1950 (13-я), 7-8 классы, 2-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=77913"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/77913.html"
---

## Statement

Vingt points sont placés sur un cercle. On les relie deux à deux par $10$ cordes qui n'ont pas d'extrémité commune et qui **ne se coupent pas**.

De combien de façons peut-on le faire ?

## Hints

1. Notez $a_n$ le nombre de façons de relier $2n$ points. Calculez $a_1$, $a_2$, $a_3$.
2. Fixez un des points. Avec quel autre point peut-il être relié ? Combien de points restent de chaque côté de cette corde ?
3. Écrivez une relation entre $a_n$ et les nombres $a_k$ plus petits, puis calculez de proche en proche jusqu'à $a_{10}$.

## Solution

Notons $a_n$ le nombre de façons de relier $2n$ points d'un cercle par $n$ cordes disjointes. On pose $a_0 = 1$ (rien à faire) ; $a_1 = 1$ et $a_2 = 2$.

**Une relation.** Fixons l'un des $2n$ points, $P$. La corde issue de $P$ coupe le cercle en deux arcs. Les points restants sont répartis sur ces deux arcs, et aucune autre corde ne peut traverser la corde de $P$ : chaque autre point est relié à un point du même arc. Chaque arc contient donc un nombre **pair** de points, disons $2k$ d'un côté et $2(n-1-k)$ de l'autre, avec $k = 0, 1, \ldots, n-1$. Pour une valeur de $k$, il y a $a_k$ façons de relier les points du premier arc et $a_{n-1-k}$ pour le second, donc $a_k \, a_{n-1-k}$ façons. Ainsi
$$a_n = a_0 a_{n-1} + a_1 a_{n-2} + \cdots + a_{n-1} a_0 .$$

**Calcul.**

- $a_3 = a_0a_2 + a_1a_1 + a_2a_0 = 2 + 1 + 2 = 5$ ;
- $a_4 = 5 + 2 + 2 + 5 = 14$ ;
- $a_5 = 14 + 5 + 4 + 5 + 14 = 42$ ;
- $a_6 = 42 + 14 + 10 + 10 + 14 + 42 = 132$ ;
- $a_7 = 132 + 42 + 28 + 25 + 28 + 42 + 132 = 429$ ;
- $a_8 = 429 + 132 + 84 + 70 + 70 + 84 + 132 + 429 = 1430$ ;
- $a_9 = 1430 + 429 + 264 + 210 + 196 + 210 + 264 + 429 + 1430 = 4862$ ;
- $a_{10} = 4862 + 1430 + 858 + 660 + 588 + 588 + 660 + 858 + 1430 + 4862 = 16796$.

**Réponse : $16\,796$ façons.**
