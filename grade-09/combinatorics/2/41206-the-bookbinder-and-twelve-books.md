---
id: "41206"
title: "Le relieur et les douze livres"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, reformulation, somme-des-premiers-entiers, combinaisons-avec-repetition]
adapted_from: null
see_also: ["41247", "41204", "0103", "4003", "41210"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30721 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 35"
  url: "https://problems.ru/view_problem_details_new.php?id=30721"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30721.html"
---

## Statement

Un relieur doit relier $12$ exemplaires identiques d'un même livre. Chaque exemplaire reçoit une
couverture rouge, verte ou bleue.

De combien de façons peut-il le faire ? (Les livres étant identiques, seul compte le nombre de
livres de chaque couleur.)

## Hints

1. Une façon de relier les livres est décrite par trois nombres : combien de livres rouges, combien de verts, combien de bleus. Que vaut leur somme ?
2. Fixe le nombre de livres rouges. Combien reste-t-il de choix pour le nombre de livres verts ? Le nombre de bleus est-il alors imposé ?
3. On trouve une somme $13 + 12 + \cdots + 1$.

## Solution

Une façon de relier les livres est décrite par le nombre $r$ de livres rouges, le nombre $v$ de
livres verts et le nombre $b$ de livres bleus. Ce sont des entiers positifs ou nuls tels que

$$r + v + b = 12 .$$

C'est le même problème que ranger $12$ boules identiques dans trois boîtes : la boîte
« rouge », la boîte « verte » et la boîte « bleue ».

Comptons en fixant $r$, qui peut valoir $0, 1, \ldots, 12$. Si $r$ est fixé, il reste
$12 - r$ livres, et $v$ peut valoir $0, 1, \ldots, 12 - r$, soit $13 - r$ valeurs. Alors
$b = 12 - r - v$ est imposé. Le nombre total de façons est

$$13 + 12 + 11 + \cdots + 2 + 1 = \frac{13 \times 14}{2} = 91 .$$

**Le relieur a $91$ façons de relier les livres.**

## Going further

Avec des boîtes et des boules, la méthode des « barres et boules » donne directement
$\binom{14}{2} = 91$ : on aligne $12$ boules et $2$ barres, et l'on choisit la place des $2$
barres parmi les $14$ places (voir l'exercice 41204).
