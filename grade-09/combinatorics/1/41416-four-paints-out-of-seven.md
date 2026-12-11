---
id: "41416"
title: "Quatre peintures parmi sept"
grade: 9
theme: combinatorics
difficulty: 1
duration_min: 5
tags: [denombrement, combinaisons, complementaire]
adapted_from: null
see_also: ["41415"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30689 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=30689"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30689.html"
---

## Statement

Un peintre possède $7$ tubes de peinture de couleurs toutes différentes. Il en emporte $4$ pour aller peindre dehors.

De combien de façons peut-il choisir ses $4$ tubes ?

## Hints

1. Choisir les $4$ tubes qu'on emporte, c'est la même chose que choisir les $3$ qu'on laisse.
2. Combien de façons de choisir $3$ tubes parmi $7$, si l'on compte d'abord avec l'ordre ?

## Solution

Choisir les $4$ tubes emportés revient exactement à choisir les $3$ tubes laissés à la maison : chaque choix de l'un détermine l'autre.

Comptons les façons de choisir $3$ tubes parmi $7$. Avec l'ordre, il y a $7 \times 6 \times 5 = 210$ façons. Un même groupe de $3$ tubes apparaît $3 \times 2 \times 1 = 6$ fois dans ce comptage (une fois pour chaque ordre). Il y a donc
$$\frac{7 \times 6 \times 5}{6} = 35$$
groupes de $3$ tubes, donc aussi $35$ groupes de $4$ tubes.

On peut vérifier directement : $\frac{7 \times 6 \times 5 \times 4}{4 \times 3 \times 2 \times 1} = \frac{840}{24} = 35$.

**Le peintre a $35$ façons de choisir ses tubes.**
