---
id: "41419"
title: "Inviter trois amis pendant cinq soirs"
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
  reference: "problems.ru, задача 30706 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 20"
  url: "https://problems.ru/view_problem_details_new.php?id=30706"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30706.html"
---

## Statement

Noé a $6$ amis. Pendant cinq soirs de suite, il en invite trois chez lui, en s'arrangeant pour que le groupe d'invités ne soit jamais deux fois le même.

De combien de façons peut-il organiser ses cinq soirées ?

## Hints

1. Commence par compter combien de groupes de $3$ amis on peut former avec $6$ amis.
2. Les soirées sont dans un ordre précis (lundi, mardi, …), et les groupes doivent être différents.

## Solution

**Les groupes possibles.** Avec l'ordre, on peut choisir $3$ amis parmi $6$ de $6 \times 5 \times 4 = 120$ façons, et chaque groupe est compté $6$ fois. Il y a donc $\frac{120}{6} = 20$ groupes différents.

**Les cinq soirées.** Le premier soir, Noé choisit l'un des $20$ groupes ; le deuxième soir, l'un des $19$ autres ; puis $18$, $17$ et $16$ choix. Cela donne
$$20 \times 19 \times 18 \times 17 \times 16 = 1\,860\,480$$
façons.

**Noé a $1\,860\,480$ façons d'organiser ses soirées.**

## Going further

On applique deux fois la même idée, à deux étages : d'abord des groupes **sans** ordre (les trois invités d'un soir), puis une suite **ordonnée** de groupes distincts (les cinq soirs).
