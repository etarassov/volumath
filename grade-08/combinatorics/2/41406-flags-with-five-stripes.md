---
id: "41406"
title: "Des drapeaux à cinq bandes"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, principe-multiplicatif, symetrie]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60377 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, гл. 2 «Комбинаторика», § 3, задача 02.043"
  url: "https://problems.ru/view_problem_details_new.php?id=60377"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60377.html"
---

## Statement

On fabrique des drapeaux formés de cinq bandes verticales de même largeur, toutes de couleurs différentes. On dispose de tissu de onze couleurs.

Le drapeau est un simple morceau de tissu, il n'est accroché à aucun mât : on peut le retourner, et un drapeau retourné est considéré comme le même drapeau.

Combien de drapeaux différents peut-on fabriquer ?

## Hints

1. Compte d'abord les suites de cinq couleurs différentes, lues de gauche à droite.
2. Quand on retourne un drapeau, l'ordre des couleurs s'inverse. Une suite peut-elle être égale à la suite inversée ?

## Solution

**Les suites de couleurs.** Lisons les bandes de gauche à droite. La première peut être de l'une des $11$ couleurs, la deuxième de l'une des $10$ autres, puis $9$, $8$ et $7$ choix. Il y a donc
$$11 \times 10 \times 9 \times 8 \times 7 = 55\,440$$
suites de couleurs.

**Le retournement.** Retourner le drapeau inverse l'ordre de ses bandes. Chaque drapeau correspond donc à deux suites : celle qu'on lit et la suite inversée. Ces deux suites sont toujours différentes, car la première bande et la dernière ont des couleurs différentes.

Chaque drapeau a donc été compté exactement deux fois, et le nombre de drapeaux est
$$\frac{55\,440}{2} = 27\,720.$$

**On peut fabriquer $27\,720$ drapeaux différents.**
