---
id: "41440"
title: "La grille de loto : six numéros sur quarante-cinq"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, principe-multiplicatif]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30707 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 21"
  url: "https://problems.ru/view_problem_details_new.php?id=30707"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30707.html"
---

## Statement

Pour jouer à un loto, on coche $6$ numéros parmi les $45$ numéros d'une grille.

a) De combien de façons peut-on remplir une grille ?

b) Après le tirage, les organisateurs veulent savoir combien de grilles différentes auraient pu avoir **exactement trois** bons numéros. Aide-les à le calculer.

## Hints

1. a) Les numéros cochés forment un groupe : l'ordre dans lequel on les coche ne compte pas.
2. b) Parmi les $45$ numéros, $6$ sont gagnants et $39$ ne le sont pas. Une grille avec exactement trois bons numéros en contient trois gagnants et trois perdants.

## Solution

a) Il s'agit de choisir $6$ numéros parmi $45$, sans ordre. Avec ordre, il y aurait $45 \times 44 \times 43 \times 42 \times 41 \times 40$ choix ; chaque groupe de $6$ numéros est compté $6! = 720$ fois. Donc
$$\binom{45}{6} = \frac{45 \times 44 \times 43 \times 42 \times 41 \times 40}{720} = 8\,145\,060.$$

b) Une telle grille se construit en deux temps :

- choisir ses $3$ bons numéros parmi les $6$ gagnants : $\binom{6}{3} = 20$ façons ;
- choisir ses $3$ autres numéros parmi les $45 - 6 = 39$ numéros perdants : $\binom{39}{3} = \dfrac{39 \times 38 \times 37}{6} = 9\,139$ façons.

Le nombre de grilles est $20 \times 9\,139 = 182\,780$.

**Réponses : a) $8\,145\,060$ grilles ; b) $182\,780$ grilles.**
