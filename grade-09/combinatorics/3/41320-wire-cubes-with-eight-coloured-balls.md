---
id: "41320"
title: "Des cubes en fil de fer à huit boules de couleur"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, cube, rotation, regroupement, factorielle]
adapted_from: null
see_also: ["41319"]
same_as: ["1812"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 108413 ; кружок ВМШ при 57 школе, 7 класс, 2005/06, занятие 21 «Сколько?», задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=108413"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/108413.html"
---

## Statement

Une usine de jouets fabrique des cubes en fil de fer avec une petite boule de couleur à chacun
des huit sommets. Le règlement impose que chaque cube porte les huit couleurs (le blanc et les
sept couleurs de l'arc-en-ciel), une par sommet.

Combien de modèles différents l'usine peut-elle fabriquer ? (Deux cubes sont du même modèle si
l'on peut passer de l'un à l'autre en le faisant tourner.)

## Hints

1. Si le cube est posé dans une position fixe, de combien de façons peut-on placer les huit
   boules ?
2. De combien de façons peut-on poser un cube donné sur la table ? Pense à la face du dessous,
   puis à la face qui est devant.
3. Un modèle est compté une fois pour chaque position.

## Solution

Si le cube est fixé, on place les $8$ boules sur les $8$ sommets de $8! = 40\,320$ façons.

Mais on peut faire tourner le cube : on peut choisir laquelle de ses $6$ faces est posée sur la
table, puis le faire pivoter sur cette face de $4$ façons (laquelle des $4$ faces latérales est
devant). Cela fait $6 \times 4 = 24$ positions. Comme les huit couleurs sont différentes, deux
positions différentes donnent deux placements différents des boules sur les sommets fixés. Chaque
modèle correspond donc à exactement $24$ des $40\,320$ placements, et le nombre de modèles est

$$\frac{8!}{24} = 8 \times 7 \times 6 \times 5 = 1\,680.$$

**L'usine peut fabriquer $1\,680$ modèles différents.**
