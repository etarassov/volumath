---
id: "41243"
title: "Quinze boules, jamais deux bleues côte à côte"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons, principe-multiplicatif, reformulation]
adapted_from: null
see_also: ["41244", "1810", "41249"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30731 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 45"
  url: "https://problems.ru/view_problem_details_new.php?id=30731"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30731.html"
---

## Statement

On range en ligne cinq boules rouges, cinq boules bleues et cinq boules vertes. Deux boules de la
même couleur ne se distinguent pas. De combien de façons peut-on le faire pour que **deux boules
bleues ne soient jamais côte à côte** ?

## Hints

1. Ignore d'abord les boules bleues : combien de façons de ranger les dix boules rouges et vertes ?
2. Les boules bleues viennent s'insérer dans la rangée des dix autres. Combien d'« espaces » y a-t-il où l'on peut en glisser une (au début, entre deux boules, à la fin) ?
3. On glisse **au plus une** boule bleue dans chaque espace.

## Solution

**Étape 1 : les boules rouges et vertes.** On range les dix boules rouges et vertes. Il suffit de
choisir lesquelles des dix places sont rouges (les autres sont vertes) : cela fait
$$\binom{10}{5} = \frac{10 \times 9 \times 8 \times 7 \times 6}{5 \times 4 \times 3 \times 2 \times 1} = 252$$
façons.

**Étape 2 : les boules bleues.** Dans la rangée de dix boules, il y a $11$ espaces où l'on peut
glisser une boule bleue : un avant la première boule, neuf entre deux boules, un après la dernière.
Pour que deux bleues ne soient jamais voisines, on met au plus une bleue par espace. Il faut donc
choisir $5$ espaces parmi $11$ :
$$\binom{11}{5} = \frac{11 \times 10 \times 9 \times 8 \times 7}{5 \times 4 \times 3 \times 2 \times 1} = 462 .$$

Chaque rangement des boules bleues, rouges et vertes s'obtient d'une seule façon à partir des deux
étapes. Le nombre total est
$$252 \times 462 = 116\,424 .$$

**Il y a $116\,424$ rangements possibles.**
