---
id: "41437"
title: "Un détachement d'un officier, deux sergents et vingt soldats"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30694 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 8"
  url: "https://problems.ru/view_problem_details_new.php?id=30694"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30694.html"
---

## Statement

Une compagnie compte $3$ officiers, $6$ sergents et $60$ soldats.

De combien de façons peut-on former un détachement composé d'un officier, de deux sergents et de $20$ soldats ?

## Hints

1. Le choix de l'officier, celui des sergents et celui des soldats sont trois choix indépendants. Que faire de leurs nombres ?
2. Pour les sergents, l'ordre dans lequel on les choisit n'a aucune importance : un détachement est un groupe, pas une liste.

## Solution

On note $\binom{n}{k}$ le nombre de façons de choisir $k$ personnes parmi $n$, sans tenir compte de l'ordre : c'est $\dfrac{n(n-1)\cdots(n-k+1)}{k(k-1)\cdots 1}$.

- L'officier : $3$ choix.
- Les deux sergents : $\binom{6}{2} = \dfrac{6 \times 5}{2} = 15$ choix.
- Les vingt soldats : $\binom{60}{20}$ choix.

Chaque choix d'officier peut être combiné avec chaque choix de sergents et chaque choix de soldats, donc on multiplie :
$$3 \times 15 \times \binom{60}{20} = 45 \binom{60}{20}.$$

**Il y a $45 \binom{60}{20}$ détachements possibles** (environ $\text{1,9} \times 10^{17}$).
