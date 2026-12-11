---
id: "42014"
title: "Un chemin unique, pas de cycle, une arête qui compte"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, arbre, connexite, raisonnement-par-l-absurde, demonstration]
adapted_from: null
see_also: ["42013", "42004", "42003", "42016"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задачи 30784, 30785 et 30788 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 6, 7 et 10"
  url: "https://problems.ru/view_problem_details_new.php?id=30784"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30784.html"
---

## Statement

Un **graphe** est un ensemble de points (les *sommets*) reliés par des traits (les *arêtes*) ; un **chemin** est une suite de sommets deux à deux consécutivement reliés, sans sommet répété ; un **cycle** est un trajet fermé sans sommet répété, sauf le départ qui est aussi l'arrivée. Un graphe est **connexe** si deux sommets quelconques sont reliés par au moins un chemin, et un **arbre** est un graphe connexe sans cycle.

1. Montrer que, dans un arbre, deux sommets quelconques sont reliés par **un seul** chemin.
2. Montrer qu'un graphe dans lequel deux sommets quelconques sont reliés par exactement un chemin est un arbre.
3. Montrer qu'en supprimant n'importe quelle arête d'un arbre, on obtient un graphe qui n'est plus connexe.

## Hints

1. Pour la question 1, supposez qu'il existe deux chemins différents entre deux sommets. Regardez l'endroit où ils se séparent et l'endroit où ils se retrouvent pour la première fois.
2. Pour la question 2, si un cycle existait, que pourrait-on dire de deux sommets de ce cycle ?
3. Pour la question 3, si le graphe restait connexe après suppression d'une arête $UV$, que pourrait-on ajouter pour former un cycle ?

## Solution

**1.** Supposons qu'il existe deux chemins différents d'un sommet $X$ à un sommet $Y$. Suivons-les ensemble depuis $X$ : ils coïncident jusqu'à un sommet $P$ où ils se séparent (leurs sommets suivants sont différents). Sur le premier chemin, après $P$, prenons le premier sommet $Q$ qui appartient aussi au second chemin (il en existe un : $Y$). Le sommet $Q$ est situé après $P$ sur le second chemin aussi, car les sommets du second chemin avant $P$ sont ceux du premier chemin avant $P$, et le premier chemin ne repasse pas par eux. Les deux morceaux de $P$ à $Q$ n'ont que $P$ et $Q$ en commun, et ils sont différents : ils forment un cycle. C'est impossible dans un arbre.

**2.** Le graphe est connexe, puisque deux sommets quelconques sont reliés. Supposons qu'il ait un cycle. Deux sommets voisins $U$ et $V$ de ce cycle sont reliés par l'arête $UV$ et aussi par le reste du cycle, qui est un autre chemin (il a au moins deux arêtes, car un cycle a au moins trois sommets). Ils sont donc reliés par deux chemins, contrairement à l'hypothèse. Il n'y a pas de cycle : c'est un arbre.

**3.** Soit $UV$ une arête d'un arbre, que l'on supprime. Supposons que le graphe obtenu reste connexe. Il y aurait alors un chemin de $U$ à $V$ n'utilisant pas l'arête $UV$. Ce chemin, complété par l'arête $UV$, formerait un cycle dans l'arbre de départ : c'est impossible. Donc $U$ et $V$ ne sont plus reliés : le graphe n'est plus connexe.

## Going further

Dans le premier exercice sur les arbres, un réseau de villages reliés par un unique itinéraire était donné comme une hypothèse. Les questions 1 et 2 montrent que cette hypothèse équivaut exactement à « relié et sans boucle ».
