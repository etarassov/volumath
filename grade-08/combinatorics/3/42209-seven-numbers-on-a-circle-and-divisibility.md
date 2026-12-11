---
id: "42209"
title: "Sept nombres sur un cercle et la divisibilité"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, divisibilite, graphe-oriente, parite, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 107630 ; олимпиада Название Турнир им.Ломоносова номер/год Название конкурс по математике Год 1997 Задача Номер 3"
  url: "https://problems.ru/view_problem_details_new.php?id=107630"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/107630.html"
---
## Statement

Sept entiers naturels non nuls sont écrits autour d'un cercle. Dans chaque paire de voisins, l'un des deux nombres est divisible par l'autre.

Montrer qu'il existe aussi **deux nombres non voisins** dont l'un est divisible par l'autre.

## Hints

1. Relie chaque paire de voisins par une flèche allant du multiple vers le diviseur (si les deux nombres sont égaux, choisis le sens que tu veux). Tu obtiens sept flèches autour du cercle.
2. Chaque flèche va soit dans le sens des aiguilles d'une montre, soit dans le sens inverse. Que se passe-t-il si les sens alternent toujours ?
3. Sept est impair. Que peux-tu en conclure sur deux flèches consécutives ?
4. Si $x \to y \to z$, que dire de $x$ et de $z$ ?

## Solution

Autour du cercle, relions chaque paire de voisins par une flèche qui va du nombre divisible vers son diviseur (si les deux nombres sont égaux, on choisit un sens au hasard). Il y a $7$ flèches.

Chaque flèche suit le cercle soit dans le sens des aiguilles d'une montre, soit dans le sens inverse.

**Les sens ne peuvent pas toujours alterner.** Numérotons les flèches de $1$ à $7$ en tournant autour du cercle. Supposons qu'il n'y ait jamais deux flèches consécutives dans le même sens. Alors les sens alternent : si la flèche $1$ va dans le sens des aiguilles d'une montre, la flèche $2$ va dans le sens inverse, la flèche $3$ dans le sens des aiguilles, et ainsi de suite. Les flèches de numéro impair vont toutes dans le même sens, donc la flèche $7$ va dans le même sens que la flèche $1$. Mais les flèches $7$ et $1$ sont consécutives sur le cercle : contradiction.

Il y a donc deux flèches consécutives qui vont dans le même sens : elles forment une chaîne $x \to y \to z$ où $x$, $y$, $z$ sont trois nombres consécutifs du cercle.

**Conclusion.** Cela veut dire que $x$ est divisible par $y$ et que $y$ est divisible par $z$. Donc $x$ est divisible par $z$. Or $x$ et $z$ ne sont pas voisins (il y a $y$ entre eux d'un côté et quatre autres nombres de l'autre côté). On a trouvé deux nombres non voisins dont l'un est divisible par l'autre.
