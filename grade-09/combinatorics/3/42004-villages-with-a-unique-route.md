---
id: "42004"
title: "Cinquante-sept villages et un seul itinéraire"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, arbre, raisonnement-par-l-absurde, recurrence]
adapted_from: null
see_also: ["42005", "42003", "42006", "42013", "42014"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32995 ; ВМШ при 57 школе, 8 класс, 1997/98, занятие 9 «Графы», № 5 (la deuxième partie est aussi dans « Ленинградские математические кружки », гл. 13, № 8 : задача 30789)"
  url: "https://problems.ru/view_problem_details_new.php?id=32995"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32995.html"
---

## Statement

Dans le pays de Zaitilchina, il y a $57$ villages, et certains sont reliés par des routes. On sait que, de chaque village, on peut aller dans n'importe quel autre, et cela **par un seul itinéraire** (un itinéraire est une suite de routes qui ne passe jamais deux fois par le même village).

1. Montrer qu'il y a un village d'où ne part qu'**une seule** route.
2. Combien y a-t-il de routes dans le pays ?

## Hints

1. Pour la question 1, partez d'un village et avancez sans jamais faire demi-tour. Pourriez-vous revenir dans un village où vous êtes déjà passé ?
2. Pour la question 2, que devient l'hypothèse si l'on supprime le village dont ne part qu'une route, avec cette route ?
3. Combien de routes supprime-t-on chaque fois ? Jusqu'à quand ?

## Solution

**1.** Partons d'un village quelconque et prenons une route. À chaque village atteint, s'il en part d'autres routes que celle par laquelle on est arrivé, on en prend une, sans faire demi-tour.

On ne peut jamais retomber sur un village déjà visité : sinon, la partie du trajet entre les deux passages formerait une boucle, et deux villages de cette boucle seraient reliés par **deux** itinéraires différents (on fait le tour dans un sens ou dans l'autre), ce qui est interdit.

Comme il n'y a qu'un nombre fini de villages, le trajet s'arrête forcément. Il ne peut s'arrêter que dans un village d'où ne part qu'une seule route, celle par laquelle on est arrivé. Un tel village existe donc.

**2.** Appelons *village terminal* un village d'où ne part qu'une route. D'après la question 1, il y en a un. Supprimons ce village et sa route.

Il reste $56$ villages, et l'hypothèse reste vraie : on va toujours de n'importe quel village à n'importe quel autre, car aucun itinéraire entre deux autres villages ne passait par le village terminal (on n'y entrerait que pour en ressortir par la même route, ce qui est interdit). Et l'itinéraire est toujours unique.

On recommence : le nouveau pays a lui aussi un village terminal, qu'on supprime avec sa route, et ainsi de suite. À chaque étape, on supprime exactement un village et une route. Après $56$ étapes, il ne reste qu'un village, et plus aucune route. On a donc supprimé $56$ routes : il y en avait **$56$**.

**Conclusion.** Il y a $56$ routes : une de moins que de villages.
