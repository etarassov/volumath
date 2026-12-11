---
id: "41244"
title: "Cinq livres sur douze, jamais deux voisins"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, combinaisons, reformulation, bijection]
adapted_from: null
see_also: ["41243", "1810"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30733 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров: АСА, 1994, гл. 11 «Комбинаторика-2», задача 47"
  url: "https://problems.ru/view_problem_details_new.php?id=30733"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30733.html"
---

## Statement

Douze livres sont alignés sur une étagère. De combien de façons peut-on en choisir cinq, de sorte
que **deux livres choisis ne soient jamais voisins** sur l'étagère ?

## Hints

1. Représente les livres choisis par des jetons noirs et les autres par des jetons blancs. Combien y a-t-il de jetons blancs ?
2. Où peut-on glisser les jetons noirs par rapport aux jetons blancs, pour qu'ils ne se touchent jamais ?
3. Il y a un espace avant le premier jeton blanc, un après le dernier, et un entre deux jetons blancs voisins.

## Solution

Colorions en noir les cinq livres choisis et en blanc les sept autres. La rangée est une suite de
$12$ jetons, dont $5$ noirs et $7$ blancs, avec la condition « deux noirs ne se touchent pas ».

Rangeons d'abord les sept jetons blancs en ligne. Ils laissent $8$ espaces : un avant le premier, six
entre deux jetons voisins, un après le dernier. Pour que deux jetons noirs ne se touchent pas, il
faut en mettre **au plus un** par espace. Choisir les positions des cinq jetons noirs revient donc
à choisir cinq espaces parmi les huit :
$$\binom{8}{5} = \binom{8}{3} = \frac{8 \times 7 \times 6}{3 \times 2 \times 1} = 56 .$$

**Il y a $56$ façons de choisir ces cinq livres.**

## Going further

Avec $n$ livres, combien de façons d'en choisir $k$ sans deux voisins ? Retrouve l'exercice
41243 : les boules bleues y jouent le rôle des livres choisis.
