---
id: "41450"
title: "Plus courts chemins dans une ville en damier"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [denombrement, chemins, quadrillage, combinaisons, coefficients-binomiaux]
adapted_from: null
see_also: ["0155", "0401"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60395 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2 «Комбинаторика», § 3, задача 02.061"
  url: "https://problems.ru/view_problem_details_new.php?id=60395"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60395.html"
---

## Statement

Une ville a un plan en damier : elle est un rectangle de $m$ blocs de large et $n$ blocs de haut, séparés par $m - 1$ rues verticales et $n - 1$ rues horizontales. On va du coin en bas à gauche au coin en haut à droite en suivant les rues.

Combien y a-t-il de plus courts chemins ?

## Hints

1. Un plus court chemin n'avance que vers la droite ou vers le haut. Combien de pas faut-il de chaque sorte ?
2. Un chemin est une suite de pas « droite » (D) et « haut » (H). Quelle est la longueur de cette suite ?
3. Pour écrire une telle suite, il suffit de choisir les positions des pas D.

## Solution

Il faut avancer de $m$ blocs vers la droite et de $n$ blocs vers le haut. Un chemin le plus court ne revient jamais en arrière : c'est une suite de $m$ pas D (droite) et $n$ pas H (haut), soit $m + n$ pas en tout. Réciproquement, chaque suite de $m$ lettres D et $n$ lettres H est un plus court chemin, et deux suites différentes donnent deux chemins différents.

Pour écrire une telle suite, on choisit les $m$ positions des lettres D parmi les $m + n$ positions ; les $n$ autres reçoivent la lettre H. Il y a donc
$$\binom{m+n}{m} = \frac{(m+n)!}{m!\,n!}$$
plus courts chemins.

Par exemple, pour $m = 9$ colonnes et $n = 5$ rangées de cases : $\binom{14}{5} = 2\,002$ chemins.

**Il y a $\binom{m+n}{m}$ plus courts chemins.**
