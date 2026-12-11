---
id: "41307"
title: "Cinq garçons et cinq filles en alternance autour d'une table"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, permutations, principe-multiplicatif, table-ronde, alternance]
adapted_from: null
see_also: ["13232"]
same_as: ["7709"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60422 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.088"
  url: "https://problems.ru/view_problem_details_new.php?id=60422"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60422.html"
---

## Statement

Autour d'une table ronde, il y a $10$ fauteuils numérotés de $1$ à $10$. On veut y installer
$5$ garçons et $5$ filles de façon que garçons et filles **alternent** : chacun a deux voisins
de l'autre sexe.

Combien y a-t-il de façons de les installer ?

## Hints

1. Les fauteuils sont numérotés : deux installations qui se déduisent l'une de l'autre en
   tournant autour de la table sont ici **différentes**.
2. Pour que les sexes alternent, les garçons occupent soit tous les fauteuils pairs, soit tous
   les fauteuils impairs.
3. Une fois ce choix fait, de combien de façons places-tu les garçons ? Et les filles ?

## Solution

Comme garçons et filles alternent autour de la table, les fauteuils $1, 3, 5, 7, 9$ sont tous
occupés par le même sexe, et les fauteuils $2, 4, 6, 8, 10$ par l'autre. Il y a donc $2$ choix :
les garçons sur les numéros impairs, ou les garçons sur les numéros pairs.

Ce choix fait, on place les $5$ garçons sur leurs $5$ fauteuils : $5! = 120$ façons. On place
ensuite les $5$ filles sur les $5$ autres fauteuils : encore $5! = 120$ façons, quel que soit
le placement des garçons.

Par le principe multiplicatif, le nombre d'installations est

$$2 \times 5! \times 5! = 2 \times 120 \times 120 = 28\,800.$$

**Il y a $28\,800$ façons d'installer les dix enfants.**

## Going further

Si les fauteuils n'étaient pas numérotés, et qu'on considérait comme identiques deux
installations qui se déduisent l'une de l'autre par une rotation de la table, chaque
installation serait comptée $10$ fois ci-dessus (une fois par rotation), et il en resterait
$28\,800 / 10 = 2\,880$.
