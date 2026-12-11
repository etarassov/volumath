---
id: "42129"
title: "Autant de flèches qui arrivent que de flèches qui partent"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe-oriente, degre, connexite, double-comptage, demonstration]
adapted_from: null
see_also: ["42138"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30824 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 46"
  url: "https://problems.ru/view_problem_details_new.php?id=30824"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30824.html"
---

## Statement

On considère des points reliés par des segments, de façon que l'on puisse aller de n'importe quel point à n'importe quel autre en suivant des segments. On met une flèche sur chaque segment, de sorte qu'en chaque point **le nombre de flèches qui arrivent est égal au nombre de flèches qui partent**.

Montrer qu'en suivant les flèches, on peut aller de n'importe quel point à n'importe quel autre.

## Hints

1. Fixez un point $A$ et regardez l'ensemble $S$ des points que l'on peut atteindre depuis $A$ en suivant les flèches. Quelles flèches sortent de $S$ ?
2. Comptez, pour tous les points de $S$, le nombre de flèches qui arrivent moins le nombre de flèches qui partent.
3. Que valent les flèches dont les deux bouts sont dans $S$ dans ce décompte ?

## Solution

Fixons un point $A$ et notons $S$ l'ensemble des points que l'on peut atteindre depuis $A$ en suivant les flèches ($A$ lui-même compris). Supposons qu'un point ne soit pas dans $S$. Voyons que c'est impossible.

**Aucune flèche ne sort de $S$.** Une flèche qui part d'un point de $S$ et arrive en un point $Y$ permettrait d'atteindre $Y$ : $Y$ serait dans $S$.

**Comptons.** Pour chaque point de $S$, notons « (arrivées) $-$ (départs) » le nombre de flèches qui y arrivent moins le nombre de flèches qui en partent. Ce nombre vaut $0$ en chaque point (c'est l'hypothèse). La somme sur tous les points de $S$ est donc $0$.

Calculons cette somme autrement, flèche par flèche.

- Une flèche dont les deux bouts sont dans $S$ compte $+1$ (en son point d'arrivée) et $-1$ (en son point de départ) : au total $0$.
- Une flèche qui sort de $S$ compterait $-1$ : il n'y en a pas.
- Une flèche qui entre dans $S$ (elle part d'un point hors de $S$ et arrive dans $S$) compte $+1$.

La somme est donc égale au nombre de flèches qui entrent dans $S$. Elle vaut $0$ : aucune flèche n'entre dans $S$.

Ainsi, aucune flèche ne sort de $S$ et aucune n'y entre : aucun segment ne relie un point de $S$ à un point hors de $S$. Mais alors on ne pourrait pas aller d'un point de $S$ à un point hors de $S$ en suivant des segments, ce qui contredit l'hypothèse que le dessin est d'un seul tenant.

**Tous les points sont donc dans $S$ : depuis $A$, on atteint n'importe quel point.** Comme $A$ était quelconque, c'est vrai pour tout point de départ. $\blacksquare$
