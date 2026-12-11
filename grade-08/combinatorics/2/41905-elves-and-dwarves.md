---
id: "41905"
title: "Les Elfes et les Nains"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [double-comptage, graphe, degre]
adapted_from: null
see_also: ["41901", "41906"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 88280 ; книга Козлова Е.Г. «Сказки и подсказки», задача 348"
  url: "https://problems.ru/view_problem_details_new.php?id=88280"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/88280.html"
---

## Statement

Dans un pays imaginaire vivent des Elfes et des Nains. Chaque Elfe connaît six Elfes et neuf Nains. Chaque Nain connaît dix Elfes et sept Nains. (Si A connaît B, alors B connaît A.)

Y a-t-il plus d'Elfes ou plus de Nains dans ce pays ?

## Hints

1. Les connaissances entre Elfes, ou entre Nains, ne servent à rien. Ne garde que les connaissances Elfe-Nain.
2. Imagine un fil tendu entre un Elfe et chaque Nain qu'il connaît. Combien de fils partent de chaque Elfe ? De chaque Nain ?
3. Compte le nombre total de fils de deux façons : en regardant les Elfes, puis en regardant les Nains.

## Solution

Ne gardons que les connaissances entre un Elfe et un Nain, et matérialisons chacune par un fil tendu entre eux. Notons $E$ le nombre d'Elfes et $N$ le nombre de Nains.

- De chaque Elfe partent $9$ fils, vers les $9$ Nains qu'il connaît. Il y a donc $9E$ fils en tout.
- De chaque Nain partent $10$ fils, vers les $10$ Elfes qu'il connaît. Il y a donc aussi $10N$ fils en tout.

C'est le même ensemble de fils, compté de deux façons. Donc
$$9E = 10N.$$

Ainsi $E = \frac{10}{9} N$, ce qui est plus grand que $N$ (il y a au moins un Nain, puisque chaque Elfe en connaît neuf).

**Conclusion.** Il y a plus d'Elfes que de Nains.

## Going further

Cette méthode, qui consiste à compter une même quantité de deux façons, s'appelle le **double comptage**. Elle revient dans beaucoup de problèmes. Montre que le nombre de Nains est pair.
