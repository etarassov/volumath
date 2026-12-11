---
id: "41425"
title: "Les rectangles qui contiennent une case donnée"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, quadrillage, rectangle]
adapted_from: null
see_also: ["3617"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30748 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 11 «Комбинаторика-2», задача 62"
  url: "https://problems.ru/view_problem_details_new.php?id=30748"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30748.html"
---

## Statement

Un échiquier rectangulaire a $m$ lignes et $n$ colonnes. On numérote les colonnes de $1$ à $n$ de gauche à droite, et les lignes de $1$ à $m$ de bas en haut. On considère la case située dans la colonne $p$ et la ligne $q$.

Combien y a-t-il de rectangles formés de cases de l'échiquier qui contiennent cette case ?

(Un rectangle formé de cases est un bloc de cases dont les côtés suivent les lignes du quadrillage ; une case seule en est un.)

## Hints

1. Un rectangle de cases est déterminé par sa case en bas à gauche et sa case en haut à droite.
2. Pour que le rectangle contienne la case $(p, q)$, où peut se trouver sa case en bas à gauche ? Combien de colonnes possibles, combien de lignes possibles ?
3. Essaie d'abord sur un exemple, par exemple $m = 3$, $n = 4$, $p = 2$, $q = 2$.

## Solution

Un rectangle de cases est déterminé par sa colonne de gauche $a$, sa colonne de droite $b$ (avec $a \leq b$), sa ligne du bas $c$ et sa ligne du haut $d$ (avec $c \leq d$).

Il contient la case $(p, q)$ exactement quand
$$a \leq p \leq b \qquad \text{et} \qquad c \leq q \leq d.$$

Ces quatre choix sont indépendants :

- $a$ peut valoir $1, 2, \ldots, p$ : $p$ choix ;
- $b$ peut valoir $p, p+1, \ldots, n$ : $n - p + 1$ choix ;
- $c$ peut valoir $1, \ldots, q$ : $q$ choix ;
- $d$ peut valoir $q, \ldots, m$ : $m - q + 1$ choix.

Par la règle du produit, le nombre de rectangles est
$$p \, q \, (n - p + 1)(m - q + 1).$$

Exemple : sur un échiquier de $3$ lignes et $4$ colonnes, la case $(2, 2)$ est contenue dans $2 \times 2 \times 3 \times 2 = 24$ rectangles.

**Il y a $p\,q\,(n - p + 1)(m - q + 1)$ rectangles.**

## Going further

Quelle case est contenue dans le plus grand nombre de rectangles ? Le produit $p(n - p + 1)$ est le plus grand quand $p$ est au milieu : ce sont les cases centrales.
