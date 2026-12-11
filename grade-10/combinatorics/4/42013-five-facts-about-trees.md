---
id: "42013"
title: "Cinq propriétés des arbres : n − 1 arêtes et au moins deux feuilles"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, arbre, connexite, demonstration, recurrence]
adapted_from: null
see_also: ["42004", "42005", "42009", "42010", "42017", "42015", "42014"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31098 (aussi 30790) ; Иванов С.В., «Математический кружок», гл. 5 «Графы», № 30"
  url: "https://problems.ru/view_problem_details_new.php?id=31098"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31098.html"
---

## Statement

Un **graphe** est un ensemble de points, appelés *sommets*, reliés par des traits, appelés *arêtes* (deux sommets sont reliés par au plus une arête). Il est **connexe** si l'on peut aller de n'importe quel sommet à n'importe quel autre en suivant des arêtes. Un **cycle** est un trajet fermé qui ne passe qu'une fois par chacun de ses sommets. Un **arbre** est un graphe connexe sans cycle. Une **feuille** est un sommet d'où ne part qu'une arête.

Montrer que :

1. dans un graphe connexe, on peut supprimer des arêtes de façon à obtenir un arbre ;
2. dans un arbre, il y a au moins deux feuilles ;
3. un arbre à $n$ sommets a exactement $n - 1$ arêtes ;
4. un graphe connexe à $n$ sommets a au moins $n - 1$ arêtes ;
5. si un graphe connexe a $n$ sommets et $n - 1$ arêtes, c'est un arbre.

## Hints

1. Tant qu'il y a un cycle, que se passe-t-il si l'on efface une arête de ce cycle ?
2. Dans un arbre, partez d'un sommet et avancez sans jamais faire demi-tour.
3. Pour la question 3, supprimez une feuille avec son arête et recommencez.
4. Les questions 4 et 5 se déduisent des précédentes.

## Solution

**1.** Si le graphe n'est pas un arbre, il contient un cycle. En effaçant une arête de ce cycle, on peut toujours aller d'une extrémité de cette arête à l'autre en faisant le tour par le reste du cycle : le graphe reste connexe. On recommence tant qu'il reste un cycle. Cela s'arrête (il y a un nombre fini d'arêtes), et il reste un graphe connexe sans cycle : un arbre.

**2.** Prenons un arbre. Il y a au moins une arête (si $n \ge 2$). Partons d'un sommet, prenons une arête, puis avançons toujours en prenant une arête différente de celle par laquelle on est arrivé. On ne revient jamais sur un sommet déjà visité (cela créerait un cycle), donc on finit par s'arrêter, dans un sommet d'où ne part que l'arête d'arrivée : c'est une feuille $F_1$. En faisant la même chose en partant de $F_1$ (on part par son unique arête), on s'arrête dans une feuille $F_2$, et $F_2 \neq F_1$ puisque le trajet ne revient jamais sur un sommet visité. Il y a au moins deux feuilles.

**3.** Par récurrence sur $n$. Pour $n = 1$, il y a $0$ arête. Pour $n \ge 2$, prenons une feuille et supprimons-la avec son arête : le graphe obtenu est encore connexe (aucun trajet entre deux autres sommets ne passait par une feuille, où l'on ne pourrait que faire demi-tour) et sans cycle : c'est un arbre à $n - 1$ sommets. Il a $n - 2$ arêtes par hypothèse de récurrence, donc l'arbre de départ en a $n - 1$.

**4.** D'après la question 1, on obtient un arbre à $n$ sommets en supprimant des arêtes. Il a $n - 1$ arêtes (question 3), donc le graphe de départ en avait au moins $n - 1$.

**5.** Si un graphe connexe à $n$ sommets et $n - 1$ arêtes n'était pas un arbre, il aurait un cycle. En supprimant une arête de ce cycle, on obtiendrait un graphe encore connexe, à $n$ sommets et $n - 2$ arêtes, ce qui contredit la question 4. C'est donc un arbre.

## Going further

Les questions 2 et 3 donnent des réponses simples à des situations très différentes : $57$ villages reliés par un unique itinéraire, un filet de volley que l'on coupe, un réseau de lignes aériennes minimal.
