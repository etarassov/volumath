---
id: "41418"
title: "Triangles et quadrilatères sur deux droites parallèles"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, disjonction-de-cas, triangle]
adapted_from: null
see_also: ["5720"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30695 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 9"
  url: "https://problems.ru/view_problem_details_new.php?id=30695"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30695.html"
---

## Statement

On a marqué $10$ points sur une droite, et $11$ points sur une autre droite parallèle à la première.

Combien existe-t-il :

a) de triangles dont les trois sommets sont parmi ces points ?

b) de quadrilatères dont les quatre sommets sont parmi ces points ?

## Hints

1. Trois points d'une même droite ne forment pas un triangle. Comment se répartissent les trois sommets d'un triangle entre les deux droites ?
2. Pour un quadrilatère, combien de sommets sur chaque droite ?
3. Pour b), une fois les quatre sommets choisis, combien de quadrilatères (sans côtés qui se croisent) ont ces sommets ?

## Solution

Le nombre de façons de choisir $2$ points parmi $p$ est $\frac{p(p-1)}{2}$ : on compte les paires ordonnées, puis on divise par $2$.

**a)** Trois points alignés ne forment pas de triangle, donc un triangle a deux sommets sur une droite et un sur l'autre.

- Deux sommets sur la première droite et un sur la seconde : $\frac{10 \times 9}{2} \times 11 = 45 \times 11 = 495$.
- Deux sommets sur la seconde droite et un sur la première : $\frac{11 \times 10}{2} \times 10 = 55 \times 10 = 550$.

Il y a donc $495 + 550 = 1045$ triangles.

**b)** Un quadrilatère ne peut pas avoir trois sommets alignés, donc il a exactement deux sommets sur chaque droite. On choisit $2$ points parmi les $10$ ($45$ façons) et $2$ parmi les $11$ ($55$ façons).

Quatre tels points forment un trapèze : les deux points du haut, les deux du bas, reliés « sans croisement ». C'est le seul quadrilatère non croisé ayant ces quatre sommets. Il y a donc
$$45 \times 55 = 2475$$
quadrilatères.

**Réponses : a) $1045$ triangles ; b) $2475$ quadrilatères.**
