---
id: "41762"
title: "La somme des derniers chiffres des diviseurs vaut 33"
grade: 8
theme: arithmetic
difficulty: 3
duration_min: 20
tags: [diviseurs, nombre-de-diviseurs, carres, parite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109436 ; Окружная олимпиада (Москва), 2007, 11 класс, задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=109436"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/109436.html"
---

## Statement

Trouver tous les nombres entiers impairs compris entre $500$ et $1000$ tels que la somme des derniers chiffres de tous leurs diviseurs (en comptant $1$ et le nombre lui-même) soit égale à $33$.

## Hints

1. Un nombre impair n'a que des diviseurs impairs. Quelle est la parité du dernier chiffre de chacun ?
2. Une somme de nombres impairs est impaire quand il y a un nombre impair de termes. Que dit-on du nombre de diviseurs ?
3. Quels sont les entiers qui ont un nombre impair de diviseurs ? Dressez la liste de ceux qui conviennent entre $500$ et $1000$.

## Solution

Un nombre impair n'a que des diviseurs impairs, dont le dernier chiffre est impair. Pour que la somme de ces derniers chiffres soit $33$, qui est impair, il faut un nombre **impair** de diviseurs.

Or les diviseurs d'un entier $n$ vont par paires $\{d, n/d\}$ : deux diviseurs distincts. Le seul cas où un diviseur est seul est $d = n/d$, c'est-à-dire $n = d^2$. Donc $n$ a un nombre impair de diviseurs si et seulement si $n$ est un carré parfait.

Les carrés d'entiers impairs entre $500$ et $1000$ sont $23^2 = 529$, $25^2 = 625$, $27^2 = 729$, $29^2 = 841$ et $31^2 = 961$.

- $529 = 23^2$ : diviseurs $1, 23, 529$ ; derniers chiffres $1 + 3 + 9 = 13$.
- $625 = 5^4$ : diviseurs $1, 5, 25, 125, 625$ ; derniers chiffres $1 + 5 + 5 + 5 + 5 = 21$.
- $729 = 3^6$ : diviseurs $1, 3, 9, 27, 81, 243, 729$ ; derniers chiffres $1 + 3 + 9 + 7 + 1 + 3 + 9 = 33$.
- $841 = 29^2$ : diviseurs $1, 29, 841$ ; derniers chiffres $1 + 9 + 1 = 11$.
- $961 = 31^2$ : diviseurs $1, 31, 961$ ; derniers chiffres $1 + 1 + 1 = 3$.

**Réponse : seul $729$ convient.**
