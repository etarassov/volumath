---
id: "41544"
title: "Tirer sur trois cibles jusqu'à les abattre toutes"
grade: 12
theme: probability-statistics
difficulty: 3
duration_min: 25
tags: [probabilite, esperance, loi-binomiale, independance, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65770 ; Заочная олимпиада по теории вероятностей и статистике, 2016, тур 1, задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=65770"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65770.html"
---

## Statement

Un tireur tire sur trois cibles, jusqu'à les avoir abattues toutes les trois. À chaque tir, il touche avec la probabilité $p$, indépendamment des autres tirs, et un tir réussi abat une cible.

a) Quelle est la probabilité qu'il lui faille exactement $5$ tirs ?

b) Quelle est l'espérance du nombre de tirs ?

## Hints

1. a) Si le $5$e tir est le dernier, que s'est-il passé lors des quatre premiers tirs ? Que vaut le $5$e tir ?
2. a) Combien de façons de placer deux réussites parmi quatre tirs ?
3. b) Pour abattre la première cible, combien de tirs en moyenne ? Écrire l'équation que vérifie cette moyenne $E_1$ en regardant le premier tir.

## Solution

**a)** Il faut exactement $5$ tirs si et seulement si, lors des $4$ premiers tirs, il y a exactement $2$ réussites, et si le $5$e tir est une réussite. Le nombre de façons de placer $2$ réussites dans $4$ tirs est $\binom{4}{2} = 6$, chacune de probabilité $p^2 (1-p)^2$. En multipliant par la probabilité $p$ du $5$e tir réussi :
$$P = 6 \, p^3 (1 - p)^2.$$

**b)** Notons $E_1$ le nombre moyen de tirs nécessaires pour obtenir **une** réussite. Au premier tir, ou bien il réussit (probabilité $p$) et on s'arrête après $1$ tir, ou bien il échoue (probabilité $1 - p$) et on est ramené à la même situation après avoir tiré une fois : 
$$E_1 = p \times 1 + (1 - p)(1 + E_1), \quad\text{d'où}\quad pE_1 = 1 \quad\text{et}\quad E_1 = \frac{1}{p}.$$
Le nombre de tirs nécessaire pour abattre les trois cibles est la somme des temps d'attente de la première, de la deuxième et de la troisième réussite. Chacun a pour espérance $\frac{1}{p}$ (après chaque réussite, la situation recommence de la même façon). Par linéarité de l'espérance, le nombre moyen de tirs est
$$\frac{3}{p}.$$
