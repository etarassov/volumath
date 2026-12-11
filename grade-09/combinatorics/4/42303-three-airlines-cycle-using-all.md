---
id: "42303"
title: "Trois compagnies aériennes et un circuit qui les utilise toutes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, cycle, raisonnement-par-l-absurde, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65077 ; Олимпиада имени Леонарда Эйлера (8 классы), 2-я олимпиада, 2010, задача 2 (Автор: Берлов С.Л.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65077"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65077.html"
---

## Statement

Dans un pays, certaines villes sont reliées par des vols directs, dans les deux sens. Deux villes sont reliées par au plus une ligne. Les lignes sont réparties entre trois compagnies aériennes, et une ligne appartient à une seule compagnie. On sait que **de chaque ville partent des vols des trois compagnies**.

Montrer qu'on peut partir d'une ville, y revenir, et utiliser sur le trajet des vols des trois compagnies, sans passer deux fois par la même ville intermédiaire.

## Hints

1. Partez d'une ville, prenez un vol de la compagnie $1$, puis un vol de la compagnie $2$, puis de la compagnie $3$, puis de nouveau $1$, $2$, $3$, et ainsi de suite. Pourquoi est-ce toujours possible ?
2. Arrêtez-vous au premier moment où vous arrivez dans une ville déjà visitée. Le morceau de trajet entre les deux passages dans cette ville est un bon candidat.
3. Combien de vols contient ce morceau au minimum ? Peut-il en contenir seulement deux ?

## Solution

Choisissons une ville de départ $A$. On prend un vol de la compagnie $1$ (il en existe un), puis, depuis la ville d'arrivée, un vol de la compagnie $2$, puis de la compagnie $3$, puis de nouveau de la compagnie $1$, et ainsi de suite en répétant $1, 2, 3, 1, 2, 3, \ldots$. C'est toujours possible, puisque de chaque ville partent des vols des trois compagnies.

Comme le nombre de villes est fini, on finit par arriver dans une ville $V$ déjà visitée. Arrêtons-nous au **premier** moment où cela arrive. Le morceau de trajet entre le premier passage en $V$ et le second est alors un circuit fermé dont **toutes les villes sont différentes** : si une ville y apparaissait deux fois, on se serait arrêté plus tôt.

Ce circuit comporte au moins $3$ vols :

- un seul vol serait un vol de $V$ vers $V$ : cela n'existe pas ;
- deux vols seraient un aller de $V$ vers une ville $W$ puis un retour de $W$ vers $V$. Or ce retour utiliserait la **même ligne** que l'aller (deux villes sont reliées par au plus une ligne), donc la même compagnie, alors que notre trajet change de compagnie à chaque vol.

Les compagnies utilisées se suivent dans l'ordre $1, 2, 3, 1, 2, 3, \ldots$. Trois vols consécutifs au moins utilisent donc les trois compagnies. Le circuit trouvé est un trajet qui revient à son point de départ sans repasser par une ville intermédiaire, en utilisant les trois compagnies. $\blacksquare$
