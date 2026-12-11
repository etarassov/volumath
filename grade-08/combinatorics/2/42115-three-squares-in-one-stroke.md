---
id: "42115"
title: "Trois carrés d'un seul trait"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, degre, parite, chemin-eulerien, connexite]
adapted_from: null
see_also: ["42107"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32095 ; Турнир им. Ломоносова, 11-й, 1988, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=32095"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32095.html"
---

## Statement

Peut-on dessiner la figure ci-dessous (trois carrés qui se coupent) sans lever le crayon et en passant exactement une fois sur chaque trait ?

![Trois carrés qui se coupent](42115-figure-1.svg)

## Hints

1. Marquez les points où deux traits se croisent, ainsi que les quatre coins de chaque carré. De combien de traits part-on, en chacun de ces points ?
2. Si l'on dessine un carré en entier d'un seul trait, où revient-on ?

## Solution

**Oui.** Voici un parcours. On numérote les carrés $1$, $2$, $3$ de haut en bas. On commence à dessiner le carré $1$ à partir d'un point où il coupe le carré $2$, jusqu'à arriver à son autre point d'intersection avec le carré $2$ ; on s'arrête là et on dessine le carré $2$, depuis ce point, jusqu'à son point d'intersection avec le carré $3$ ; on dessine alors en entier le carré $3$ (on revient à ce même point), puis on finit le carré $2$ (en revenant à son point de départ), puis le carré $1$.

Plus simplement, on peut compter : chaque point où deux traits se croisent est le départ de $4$ traits ; chaque coin de carré est le départ de $2$ traits ; tous ces nombres sont **pairs**, et la figure est d'un seul tenant. Dans ces conditions, on peut toujours la dessiner d'un seul trait (voir l'exercice « Cent cercles tracés d'un seul trait »).

**Oui, on peut dessiner la figure sans lever le crayon.**
