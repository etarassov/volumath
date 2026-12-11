---
id: "41635"
title: "Combien de grilles de loto pour être sûr d'avoir au moins un bon numéro ?"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, principe-des-tiroirs, minimum, construction, loterie]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32044 ; Турнир им. Ломоносова, 8-й, 1985, задача 4. Sportloto « 6 из 49 » transposé en loto français 6 numéros parmi 49 (sans numéro complémentaire)"
  url: "https://problems.ru/view_problem_details_new.php?id=32044"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/32044.html"
---

## Statement

Au loto, on coche $6$ numéros distincts parmi $49$ sur une grille. Le tirage désigne lui aussi $6$ numéros distincts parmi les $49$. On dit qu'on a « un bon numéro » si la grille contient au moins un numéro tiré.

Quel est le plus petit nombre de grilles qu'il faut remplir pour être **certain** que, quel que soit le tirage, l'une d'elles au moins contienne un bon numéro ?

## Hints

1. Combien de numéros sont couverts par $k$ grilles, au maximum ?
2. Avec peu de grilles, il reste des numéros qu'aucune grille ne contient. Combien faut-il qu'il en reste pour que le tirage puisse tous les prendre ?
3. Le tirage compte $6$ numéros : à partir de combien de numéros non couverts est-il possible de s'y cacher ?

## Solution

**Avec $k$ grilles, on couvre au plus $6k$ numéros** (si les grilles n'ont aucun numéro en commun). Il reste donc au moins $49 - 6k$ numéros qu'aucune grille ne contient.

*Sept grilles ne suffisent pas.* Avec $7$ grilles, on couvre au plus $42$ numéros : il en reste au moins $7$ non couverts. Le tirage peut alors être formé de $6$ de ces numéros, et aucune grille n'a de bon numéro.

*Huit grilles suffisent.* Prenons les grilles $\{1, \ldots, 6\}$, $\{7, \ldots, 12\}$, $\ldots$, $\{43, \ldots, 48\}$ : elles couvrent $48$ numéros, et seul le $49$ n'est couvert par aucune grille. Un tirage a $6$ numéros, il ne peut donc pas être uniquement formé du seul numéro $49$ : au moins un de ses numéros se trouve sur une grille.

**Il faut (et il suffit de) $8$ grilles.**
