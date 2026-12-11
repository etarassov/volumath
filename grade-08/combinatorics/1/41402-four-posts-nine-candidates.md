---
id: "41402"
title: "Quatre postes et neuf candidats"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 5
tags: [denombrement, principe-multiplicatif, arrangements]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60378 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, гл. 2 «Комбинаторика», § 3, задача 02.044"
  url: "https://problems.ru/view_problem_details_new.php?id=60378"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60378.html"
---

## Statement

Une association doit pourvoir quatre postes différents : président, trésorier, secrétaire et responsable du matériel. Neuf personnes sont candidates, et une même personne ne peut pas occuper deux postes.

De combien de façons peut-on attribuer les quatre postes ?

## Hints

1. Pourvois les postes l'un après l'autre, en commençant par le président.
2. Une fois le président choisi, combien de candidats restent pour le poste de trésorier ?

## Solution

On choisit d'abord le président : $9$ possibilités. Il reste alors $8$ candidats pour le poste de trésorier, puis $7$ pour celui de secrétaire, puis $6$ pour le matériel.

Par la règle du produit, le nombre d'attributions est
$$9 \times 8 \times 7 \times 6 = 3024.$$

Ici l'ordre compte : Alice présidente et Bruno trésorier, ce n'est pas la même chose que Bruno président et Alice trésorière. C'est pourquoi on ne divise par rien.

**Il y a $3024$ façons d'attribuer les postes.**
