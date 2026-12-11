---
id: "41563"
title: "Neuf garçons, trois filles et des totaux égaux"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 10
tags: [tournoi, paires, denombrement]
adapted_from: null
see_also: ["41504", "41560"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116799 ; Московская математическая регата, 2012/13, 9 класс, задача 9.2.3"
  url: "https://problems.ru/view_problem_details_new.php?id=116799"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116799.html"
---

## Statement

Un tournoi d'échecs réunit $9$ garçons et $3$ filles. Chacun joue exactement une partie contre chacun des autres. Une victoire rapporte $1$ point, une partie nulle $0,5$ point, une défaite $0$ point.

Est-il possible qu'à la fin, le total des points de tous les garçons soit égal au total des points de toutes les filles ?

## Hints

1. Combien de points sont distribués dans tout le tournoi ?
2. Regarde seulement les parties que les garçons jouent entre eux. Qui récupère ces points-là ?

## Solution

Chaque partie distribue exactement $1$ point.

**Le total du tournoi.** Il y a $12$ joueurs, donc $12 \times 11 : 2 = 66$ parties et $66$ points distribués. Si les deux totaux étaient égaux, chacun vaudrait $33$.

**Les parties entre garçons.** Les $9$ garçons jouent entre eux $9 \times 8 : 2 = 36$ parties. Les $36$ points de ces parties vont forcément à des garçons. Les garçons ont donc au moins $36$ points, plus que $33$.

**Réponse.** Non, c'est impossible : les garçons ont toujours au moins $36$ points, alors que l'égalité demanderait $33$ points de chaque côté.
