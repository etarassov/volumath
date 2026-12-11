---
id: "41611"
title: "Avec ou sans le chiffre 1 ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, principe-multiplicatif, complementaire, chiffres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60344 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3, задача 45 (б) ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, задача 2.10 (б)"
  url: "https://problems.ru/view_problem_details_new.php?id=60344"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60344.html"
---

## Statement

1. Parmi les entiers de $1$ à $1\,000$, lesquels sont les plus nombreux : ceux dont
   l'écriture contient au moins un chiffre $1$, ou les autres ?
2. Même question pour les nombres à sept chiffres.

## Hints

1. Il est plus facile de compter les nombres qui **ne contiennent pas** de $1$.
2. Pour la question 1, écris chaque nombre de $0$ à $999$ avec exactement trois chiffres, en
   complétant par des zéros à gauche : $7$ devient $007$.
3. Pour la question 2, le premier chiffre n'a pas le droit d'être $0$. Combien de choix lui
   reste-t-il s'il ne doit pas non plus être $1$ ?

## Solution

**1.** Écrivons les entiers de $0$ à $999$ avec trois chiffres, en ajoutant des zéros à
gauche. Un tel nombre ne contient pas de $1$ quand chacun de ses trois chiffres est pris parmi
les $9$ chiffres autres que $1$ : il y en a $9^3 = 729$. Parmi eux se trouve $000$, qui n'est
pas entre $1$ et $1\,000$. Et $1\,000$ contient un $1$.

Entre $1$ et $1\,000$, il y a donc $728$ nombres sans chiffre $1$, et
$1\,000 - 728 = 272$ nombres avec au moins un chiffre $1$.

**Les nombres sans chiffre $1$ sont les plus nombreux** ($728$ contre $272$).

**2.** Il y a $9 \times 10^6 = 9\,000\,000$ nombres à sept chiffres. Comptons ceux qui n'ont
pas de $1$ : le premier chiffre n'est ni $0$ ni $1$, soit $8$ choix ; chacun des six autres
n'est pas $1$, soit $9$ choix. Il y en a

$$8 \times 9^6 = 8 \times 531\,441 = 4\,251\,528 ,$$

ce qui est moins que la moitié de $9\,000\,000$. Les nombres avec au moins un $1$ sont donc
$9\,000\,000 - 4\,251\,528 = 4\,748\,472$.

**Cette fois, les nombres qui contiennent un $1$ sont les plus nombreux.**

## Going further

À partir de combien de chiffres les nombres qui contiennent un $1$ deviennent-ils
majoritaires ? Il s'agit de trouver le premier $n$ pour lequel $8 \times 9^{n-1}$ est plus
petit que la moitié de $9 \times 10^{n-1}$.
