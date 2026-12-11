---
id: "42006"
title: "Trois routes au départ de chaque ville : il y a une boucle"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [graphe, degre, cycle, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["42004", "42005"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30787 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 9"
  url: "https://problems.ru/view_problem_details_new.php?id=30787"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30787.html"
---

## Statement

Dans un pays, de chaque ville partent exactement **trois** routes (deux villes sont reliées par au plus une route). Montrer que l'on peut partir d'une ville, parcourir plusieurs routes sans jamais passer deux fois par la même ville, sauf la ville de départ où l'on revient à la fin. Autrement dit, montrer qu'il existe une **boucle**.

## Hints

1. Partez d'une ville et avancez sans jamais faire demi-tour. Peut-on toujours continuer ?
2. Il n'y a qu'un nombre fini de villes. Que finit-il par arriver ?

## Solution

Partons d'une ville quelconque et suivons une route. Chaque fois que l'on arrive dans une ville, il en part trois routes : une est celle par laquelle on est arrivé, il en reste donc deux, et on peut toujours **continuer sans faire demi-tour**.

Comme il n'y a qu'un nombre fini de villes, on finit par arriver dans une ville où l'on est déjà passé. Notons $V$ la première ville visitée pour la deuxième fois. Entre les deux passages en $V$, on n'est passé qu'une fois par chacune des autres villes (sinon une autre ville aurait été visitée deux fois avant $V$). Cette partie du trajet est donc une boucle : on part de $V$, on passe par des villes toutes différentes, et on revient en $V$.

Cette boucle compte au moins trois villes : on n'a pas fait demi-tour, et deux villes ne sont reliées que par une route.

Il existe donc une boucle.

## Going further

Le même argument marche dès que de chaque ville partent **au moins deux** routes. En revanche, il tombe en panne s'il y a une ville d'où ne part qu'une route : on peut s'y retrouver coincé. Les deux exercices précédents montrent qu'un pays sans boucle a toujours de telles villes.
