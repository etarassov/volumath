---
id: "41405"
title: "Une commission sans couple"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, principe-multiplicatif, choix]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30697 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 11"
  url: "https://problems.ru/view_problem_details_new.php?id=30697"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30697.html"
---

## Statement

On veut former une commission de trois personnes en les choisissant parmi quatre couples mariés, mais deux membres d'une même famille ne doivent jamais siéger ensemble dans la commission.

Combien de commissions différentes peut-on former ?

## Hints

1. Trois personnes de trois familles différentes : combien de familles ne sont pas représentées ?
2. Choisis d'abord la famille absente, puis, dans chacune des trois autres familles, qui la représente.

## Solution

Les trois membres viennent de trois familles différentes. Comme il y a quatre familles, exactement une famille n'est pas représentée.

- On choisit la famille absente : $4$ possibilités.
- Dans chacune des trois autres familles, on choisit le représentant, le mari ou la femme : $2$ possibilités à chaque fois, soit $2 \times 2 \times 2 = 8$.

Chaque commission est obtenue exactement une fois de cette façon. Par la règle du produit, il y a
$$4 \times 8 = 32$$
commissions.

**On peut former $32$ commissions.**

## Going further

Sans la contrainte, il y aurait $\frac{8 \times 7 \times 6}{6} = 56$ commissions de trois personnes parmi huit. On peut retrouver $32$ en retirant celles qui contiennent un couple : on choisit le couple ($4$ façons) et le troisième membre ($6$ façons), soit $24$, et $56 - 24 = 32$.
