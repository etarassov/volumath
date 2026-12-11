---
id: "42207"
title: "Deux équipes à égalité : un cycle de trois équipes"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, tournoi, graphe-oriente, demonstration, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["42212", "13609"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30829 ; книга Автор Генкин С.А., Итенберг И.В., Фомин Д.В. Год издания 1994 Название Ленинградские математические кружки глава Номер 13 Название Графы-2 задача Номер 051"
  url: "https://problems.ru/view_problem_details_new.php?id=30829"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30829.html"
---
## Statement

Des équipes jouent un tournoi de volley-ball où chaque équipe rencontre une fois chacune des autres. Il n'y a pas de match nul, et une victoire vaut un point.

Deux équipes ont terminé avec le même nombre de points.

Montrer qu'il existe trois équipes $A$, $B$, $C$ telles que $A$ a battu $B$, $B$ a battu $C$ et $C$ a battu $A$.

## Hints

1. Appelle $X$ et $Y$ les deux équipes à égalité, avec $X$ qui a battu $Y$ (l'une des deux a battu l'autre). Regarde les équipes que $Y$ a battues.
2. Imagine que toutes les équipes battues par $Y$ aient aussi été battues par $X$. Que dire du nombre de victoires de $X$ comparé à celui de $Y$ ?
3. Il y a donc une équipe $C$ battue par $Y$ mais pas par $X$. Qui a gagné le match entre $X$ et $C$ ?

## Solution

Soient $X$ et $Y$ deux équipes qui ont le même nombre de victoires. L'une a battu l'autre ; appelons $X$ celle qui a gagné. Ainsi $X$ a battu $Y$.

**Une équipe battue par $Y$ mais pas par $X$.** Supposons, par l'absurde, que toute équipe battue par $Y$ ait aussi été battue par $X$. Alors les victoires de $X$ comprennent toutes les victoires de $Y$, et en plus la victoire sur $Y$ elle-même (qui n'est pas une victoire de $Y$). Donc $X$ aurait strictement plus de victoires que $Y$, ce qui contredit l'égalité des points.

Il existe donc une équipe $C$ que $Y$ a battue, mais que $X$ n'a pas battue. Comme il n'y a pas de match nul, $C$ a battu $X$. De plus $C$ est différente de $X$ puisque $X$ n'a pas battu $C$ et que $C$ a battu $X$ ; et $C$ est différente de $Y$ puisque $Y$ a battu $C$.

**Le cycle.** On a :

- $X$ a battu $Y$,
- $Y$ a battu $C$,
- $C$ a battu $X$.

Les équipes $A = X$, $B = Y$ et $C$ conviennent.
