---
id: "41819"
title: "Les lettres de l'équipe"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [divisibilite, denombrement, diviseurs, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64683 ; Московская устная олимпиада для 6-7 классов, 2014 (12-я), 6 класс, задача 6.4 (автор Д.Э. Шноль)"
  url: "https://problems.ru/view_problem_details_new.php?id=64683"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/64683.html"
---

## Statement

Un groupe d'amis s'écrit des lettres : chaque lettre est reçue par **tous** les membres du groupe, sauf son auteur. Chacun a écrit le même nombre de lettres, et au total $440$ lettres ont été reçues (chaque exemplaire reçu par une personne compte pour une lettre).

Combien de personnes le groupe pouvait-il compter ?

## Hints

1. Note $n$ le nombre de personnes et $k$ le nombre de lettres écrites par chacune.
2. Combien d'exemplaires reçus produit une lettre ? Combien en produisent les $k$ lettres d'une personne ?
3. Le nombre $n(n-1)$ doit être un diviseur de $440$.

## Solution

Soit $n$ le nombre de personnes et $k$ le nombre de lettres écrites par chacune. Une lettre est reçue par les $n - 1$ autres personnes, donc l'ensemble des lettres produit $n \times k \times (n-1)$ exemplaires reçus :
$$k \cdot n(n-1) = 440.$$

Donc $n(n-1)$ est un diviseur de $440$, et en particulier $n$ et $n - 1$ sont **tous les deux** des diviseurs de $440$. Les diviseurs de $440 = 2^3 \times 5 \times 11$ sont
$$1,\ 2,\ 4,\ 5,\ 8,\ 10,\ 11,\ 20,\ 22,\ 40,\ 44,\ 55,\ 88,\ 110,\ 220,\ 440.$$
Parmi eux, les seules paires de nombres consécutifs $(n-1, n)$ sont $(1, 2)$, $(4, 5)$ et $(10, 11)$. On vérifie que chacune convient, car $2$, $20$ et $110$ divisent $440$ :

- $n = 2$ : $k = 440 / 2 = 220$ lettres par personne ;
- $n = 5$ : $k = 440 / 20 = 22$ ;
- $n = 11$ : $k = 440 / 110 = 4$.

**Conclusion :** le groupe comptait $2$, $5$ ou $11$ personnes.
