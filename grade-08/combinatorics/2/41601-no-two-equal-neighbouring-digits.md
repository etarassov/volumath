---
id: "41601"
title: "Jamais deux chiffres voisins égaux"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, chiffres]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30744 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 58 (la réponse imprimée sur le site est illisible, recalculée ici)"
  url: "https://problems.ru/view_problem_details_new.php?id=30744"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30744.html"
---

## Statement

Combien y a-t-il d'entiers de $0$ à $999\,999$ dont l'écriture décimale ne contient jamais
deux chiffres égaux côte à côte ?

Par exemple $1\,213$ convient, mais $1\,223$ ne convient pas.

## Hints

1. Sépare les nombres selon leur nombre de chiffres : un chiffre, deux chiffres, …, six
   chiffres.
2. Pour un nombre à $k$ chiffres, choisis les chiffres de gauche à droite. Combien de choix
   pour le premier ? Et pour chacun des suivants, une fois le précédent connu ?
3. Pour chaque chiffre après le premier, un seul chiffre est interdit : celui qui le précède.

## Solution

Les nombres à un seul chiffre, de $0$ à $9$, conviennent tous : il y en a $10$.

Prenons maintenant $k$ entre $2$ et $6$ et comptons les nombres à $k$ chiffres qui
conviennent, en choisissant les chiffres de gauche à droite.

- Le premier chiffre ne peut pas être $0$ : il y a $9$ choix.
- Le deuxième chiffre peut être n'importe lequel des $10$ chiffres, sauf celui qui le
  précède : $9$ choix, quel que soit le premier.
- De même, chaque chiffre suivant a $9$ choix : tout sauf le chiffre juste avant.

Il y a donc $9^k$ nombres à $k$ chiffres qui conviennent. Au total :

$$10 + 9^2 + 9^3 + 9^4 + 9^5 + 9^6 = 10 + 81 + 729 + 6\,561 + 59\,049 + 531\,441 .$$

**Il y a $597\,871$ tels entiers.**

## Going further

Avec la même idée, combien de mots de $8$ lettres, écrits avec les $26$ lettres de l'alphabet,
n'ont jamais deux lettres identiques côte à côte ?
