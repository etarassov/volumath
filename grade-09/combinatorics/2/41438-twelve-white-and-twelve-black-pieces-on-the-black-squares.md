---
id: "41438"
title: "Douze pions blancs et douze pions noirs sur les cases noires"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, combinaisons, principe-multiplicatif, echiquier]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30701 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 15"
  url: "https://problems.ru/view_problem_details_new.php?id=30701"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30701.html"
---

## Statement

De combien de façons peut-on poser $12$ pions blancs et $12$ pions noirs sur les cases noires d'un échiquier ?

On pose au plus un pion par case, et les pions de même couleur sont indiscernables.

## Hints

1. Combien y a-t-il de cases noires sur un échiquier ?
2. Commence par placer les pions blancs seulement : on choisit $12$ cases parmi les cases noires.
3. Une fois les blancs posés, combien de cases noires restent libres pour les pions noirs ?

## Solution

Un échiquier a $64$ cases dont la moitié, soit $32$, sont noires.

- On choisit les $12$ cases des pions blancs parmi les $32$ : $\binom{32}{12}$ façons (l'ordre ne compte pas, les pions sont identiques).
- Il reste $32 - 12 = 20$ cases noires libres. On choisit les $12$ cases des pions noirs parmi elles : $\binom{20}{12}$ façons.

Chaque placement des blancs se combine avec chaque placement des noirs :
$$\binom{32}{12} \times \binom{20}{12} = \frac{32!}{12!\,20!} \times \frac{20!}{12!\,8!} = \frac{32!}{12!\,12!\,8!}.$$

**Il y a $\dfrac{32!}{12!\,12!\,8!}$ placements possibles** (environ $\text{2,8} \times 10^{13}$).

On retrouve la même formule en rangeant les $32$ cases en trois paquets : $12$ blanches, $12$ noires, $8$ vides.
