---
id: "41209"
title: "Sept boules blanches et deux noires dans neuf poches"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons-avec-repetition, principe-multiplicatif, coefficients-binomiaux]
adapted_from: null
see_also: ["41211", "41204", "41210"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30727 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 41"
  url: "https://problems.ru/view_problem_details_new.php?id=30727"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30727.html"
---

## Statement

Un billard a $9$ poches, toutes différentes. On veut y placer $7$ boules blanches identiques et
$2$ boules noires identiques. Une poche peut recevoir plusieurs boules, ou aucune.

De combien de façons peut-on le faire ?

## Hints

1. Les boules blanches et les boules noires se placent indépendamment : compte séparément.
2. Ranger $7$ boules identiques dans $9$ poches : aligne $7$ boules et $8$ barres.
3. Le résultat est un produit de deux coefficients binomiaux.

## Solution

Le placement des boules blanches et celui des boules noires sont indépendants, donc le nombre
cherché est le produit des deux nombres de placements.

**Les blanches.** Ranger $7$ boules identiques dans $9$ poches numérotées, c'est aligner $7$
boules et $8$ barres : les boules avant la première barre vont dans la poche $1$, etc. Il y a

$$\binom{15}{8} = 6435$$

façons.

**Les noires.** De même, $2$ boules identiques et $8$ barres :

$$\binom{10}{8} = \binom{10}{2} = 45$$

façons. (On peut le vérifier directement : les deux noires sont dans la même poche, $9$ cas, ou
dans deux poches différentes, $\frac{9 \times 8}{2} = 36$ cas.)

**Total.**

$$6435 \times 45 = 289\,575 .$$

**Il y a $289\,575$ façons de placer les boules.**
