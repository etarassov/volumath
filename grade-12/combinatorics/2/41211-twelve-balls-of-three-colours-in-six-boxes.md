---
id: "41211"
title: "Douze boules de trois couleurs dans six boîtes"
grade: 12
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons-avec-repetition, principe-multiplicatif]
adapted_from: null
see_also: ["41209", "41212"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30729 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 43"
  url: "https://problems.ru/view_problem_details_new.php?id=30729"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30729.html"
---

## Statement

On dispose de $4$ boules noires identiques, $4$ boules blanches identiques et $4$ boules bleues
identiques. De combien de façons peut-on les répartir dans $6$ boîtes différentes ? (Une boîte
peut rester vide.)

## Hints

1. Les boules de couleurs différentes se rangent indépendamment les unes des autres.
2. Combien de façons de ranger $4$ boules identiques dans $6$ boîtes ? Aligne $4$ boules et $5$ barres.

## Solution

Les noires, les blanches et les bleues se rangent indépendamment : le nombre cherché est le
produit des trois nombres de rangements.

Ranger $4$ boules identiques dans $6$ boîtes numérotées revient à aligner $4$ boules et $5$
barres (les boules avant la première barre vont dans la boîte $1$, etc.), donc à choisir les
places des $5$ barres parmi $9$ :

$$\binom{9}{5} = \binom{9}{4} = \frac{9 \times 8 \times 7 \times 6}{24} = 126 .$$

C'est vrai pour chacune des trois couleurs, d'où

$$126^3 = 2\,000\,376 .$$

**Il y a $2\,000\,376$ façons de répartir les boules.**
