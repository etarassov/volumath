---
id: "41908"
title: "Des villes qui ont au moins la moitié des routes"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, connexite, degre, raisonnement-par-l-absurde, principe-des-tiroirs]
adapted_from: null
see_also: ["41909", "13457", "41907"]
same_as: ["4224"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30428 ; книга Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки» (1994), гл. 6 «Графы-1», задача 15"
  url: "https://problems.ru/view_problem_details_new.php?id=30428"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30428.html"
---

## Statement

Un pays compte $n$ villes. Chaque route relie deux villes, et de **chaque** ville partent au moins $\frac{n-1}{2}$ routes. Montrer que l'on peut aller de n'importe quelle ville à n'importe quelle autre en suivant des routes (éventuellement en passant par d'autres villes).

## Hints

1. Prends deux villes $A$ et $B$ et suppose qu'on ne puisse pas aller de l'une à l'autre. Les routes qui partent de $A$ et celles qui partent de $B$ peuvent-elles aboutir à une même ville ?
2. Compte les villes voisines de $A$, les villes voisines de $B$, puis $A$ et $B$ eux-mêmes.
3. Regarde si le total dépasse $n$.

## Solution

Prenons deux villes quelconques $A$ et $B$ et supposons, par l'absurde, qu'on ne puisse pas aller de $A$ à $B$.

- Les villes voisines de $A$ (reliées directement à $A$) et les villes voisines de $B$ sont **toutes différentes** : si une ville $C$ était voisine des deux, on irait de $A$ à $B$ en passant par $C$.
- Ni $A$ ni $B$ ne figurent parmi ces voisines : $A$ n'est pas voisine de $B$ (sinon on irait directement de $A$ à $B$).

Comptons maintenant les villes du pays. Il y a au moins $\frac{n-1}{2}$ voisines de $A$, au moins $\frac{n-1}{2}$ voisines de $B$, et les deux villes $A$ et $B$. Cela fait au moins
$$\frac{n-1}{2} + \frac{n-1}{2} + 2 = n + 1$$
villes, toutes distinctes. Mais le pays n'en compte que $n$ : c'est une contradiction.

**Conclusion.** On peut aller de $A$ à $B$, et comme ces deux villes étaient quelconques, on peut aller de n'importe quelle ville à n'importe quelle autre.

## Going further

Le nombre $\frac{n-1}{2}$ est-il le meilleur possible ? Pour $n = 6$, trouve un pays où chaque ville a au moins $2$ routes mais où l'on ne peut pas aller de chaque ville à chaque autre.
