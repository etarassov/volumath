---
id: "41610"
title: "La langue de la tribu Mumbo-Jumbo"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, principe-multiplicatif, principe-additif, mots]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60340 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», 1994, гл. 3, задача 10 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, задача 02.006"
  url: "https://problems.ru/view_problem_details_new.php?id=60340"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60340.html"
---

## Statement

L'alphabet de la tribu Mumbo-Jumbo n'a que trois lettres. Dans leur langue, un mot est
n'importe quelle suite de **une à quatre** lettres de cet alphabet.

Combien de mots la langue de la tribu Mumbo-Jumbo compte-t-elle ?

## Hints

1. Compte séparément les mots d'une lettre, de deux lettres, de trois lettres, de quatre
   lettres.
2. Pour un mot de quatre lettres, combien de choix pour chaque lettre ?

## Solution

Un mot de $k$ lettres s'obtient en choisissant chacune des $k$ lettres parmi les $3$ de
l'alphabet, indépendamment : il y a $3^k$ mots de $k$ lettres. Les mots de longueurs
différentes sont différents, on additionne :

$$3 + 3^2 + 3^3 + 3^4 = 3 + 9 + 27 + 81 = 120 .$$

**La langue compte $120$ mots.**

## Going further

Une langue à $26$ lettres dont les mots ont au plus $4$ lettres aurait
$26 + 26^2 + 26^3 + 26^4 = 475\,254$ mots. Et si les mots ont au plus $10$ lettres, peut-on
trouver le total sans additionner dix nombres ?
