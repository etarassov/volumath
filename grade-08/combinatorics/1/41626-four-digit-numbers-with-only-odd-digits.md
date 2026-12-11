---
id: "41626"
title: "Les nombres sympathiques : quatre chiffres, tous impairs"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 8
tags: [denombrement, principe-multiplicatif, chiffres]
adapted_from: null
see_also: ["41625"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60349 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров, «АСА», 1994, гл. 3 (Комбинаторика-1), задача 006 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 1. Le texte du problème est repris tel quel, sans solution dans la source"
  url: "https://problems.ru/view_problem_details_new.php?id=60349"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60349.html"
---

## Statement

On appelle un entier naturel « sympathique » si on n'utilise que des chiffres impairs pour l'écrire.
Par exemple, $1\,375$ et $9$ sont sympathiques, $1\,324$ ne l'est pas.

Combien existe-t-il de nombres sympathiques de quatre chiffres ?

## Hints

1. Quels sont les chiffres impairs ? Il y en a combien ?
2. Combien de choix pour le premier chiffre ? pour le deuxième ?
3. Aucun des chiffres impairs n'est $0$, donc il n'y a aucune restriction sur le premier chiffre.

## Solution

Les chiffres impairs sont $1, 3, 5, 7, 9$ : il y en a cinq. Chacun des quatre chiffres du nombre peut
être choisi parmi ces cinq, indépendamment des autres (le premier chiffre n'est jamais $0$, il n'y a donc
rien à exclure). Par le principe multiplicatif, il y a

$$5 \times 5 \times 5 \times 5 = 5^4 = 625$$

nombres.

**Il y a $625$ nombres sympathiques de quatre chiffres.**
