---
id: "41634"
title: "Sept grandes boîtes, dix boîtes pleines : combien de boîtes en tout ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [denombrement, invariant, boites, recurrence]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32052 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 1, § 3, задача 01.057 ; Турнир городов"
  url: "https://problems.ru/view_problem_details_new.php?id=32052"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/32052.html"
---

## Statement

On avait sept grandes boîtes, toutes vides. On en a choisi quelques-unes et on a mis dans chacune d'elles
sept boîtes plus petites (vides au départ, et qui ne sont pas emboîtées les unes dans les autres). Puis on a recommencé
avec certaines des boîtes, toutes vides au moment où on les a choisies, en mettant encore sept boîtes dans chacune, et ainsi de suite.

À la fin, il y a exactement $10$ boîtes qui ne sont pas vides (toutes les autres sont vides).

Combien y a-t-il de boîtes en tout ?

## Hints

1. Que se passe-t-il pour le nombre total de boîtes à chaque fois qu'on remplit une boîte ?
2. Combien de boîtes devient-on « non vides » à chaque opération ?
3. Combien y a-t-il eu d'opérations ?

## Solution

À chaque opération, on prend une boîte **vide** et on y range sept nouvelles boîtes. Deux choses changent :

- la boîte choisie devient non vide : le nombre de boîtes non vides augmente de $1$ ;
- on ajoute $7$ boîtes : le nombre total de boîtes augmente de $7$.

À la fin, il y a $10$ boîtes non vides, il y a donc eu exactement $10$ opérations. Le nombre total de boîtes est

$$7 + 10 \times 7 = 77 .$$

**Il y a $77$ boîtes en tout.**
