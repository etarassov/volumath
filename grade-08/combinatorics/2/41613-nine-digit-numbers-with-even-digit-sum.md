---
id: "41613"
title: "Les nombres à neuf chiffres dont la somme des chiffres est paire"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, appariement, parite, chiffres, bijection]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60347 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3, задача 48 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, задача 02.013"
  url: "https://problems.ru/view_problem_details_new.php?id=60347"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60347.html"
---

## Statement

Combien y a-t-il de nombres à neuf chiffres dont la somme des chiffres est paire ?

## Hints

1. Combien y a-t-il de nombres à neuf chiffres en tout ?
2. Regarde deux nombres qui ne diffèrent que par leur dernier chiffre, $0$ pour l'un et $1$
   pour l'autre. Que peux-tu dire de leurs sommes de chiffres ?
3. Range tous les nombres à neuf chiffres en paires de ce type.

## Solution

Il y a $9 \times 10^8$ nombres à neuf chiffres (le premier chiffre a $9$ choix, chacun des
huit autres en a $10$).

Rangeons-les par paires : un nombre qui se termine par $0$ avec le nombre qui le suit,
terminé par $1$ ; un nombre terminé par $2$ avec celui terminé par $3$, et ainsi de suite
jusqu'à $8$ avec $9$. Par exemple

$$(100\,000\,000 ;\ 100\,000\,001), \quad (100\,000\,002 ;\ 100\,000\,003), \quad \ldots, \quad (999\,999\,998 ;\ 999\,999\,999).$$

Chaque nombre à neuf chiffres est dans exactement une paire. Dans une paire, les deux nombres
ont les mêmes huit premiers chiffres, et le dernier chiffre du second vaut un de plus que celui
du premier. Leurs sommes de chiffres sont donc deux entiers consécutifs : **une** est paire,
l'autre impaire.

Il y a $\frac{9 \times 10^8}{2}$ paires, et chacune fournit exactement un nombre qui convient.

**Il y a $450\,000\,000$ nombres à neuf chiffres dont la somme des chiffres est paire**,
c'est-à-dire exactement la moitié.

## Going further

Une autre façon de voir : choisis librement les huit premiers chiffres ($9 \times 10^7$
façons) ; il reste exactement $5$ choix du dernier chiffre qui rendent la somme paire.

Combien y a-t-il de nombres à neuf chiffres dont la somme des chiffres est divisible par $5$ ?
