---
id: "41927"
title: "Le statisticien et les puissances de deux"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, degre, double-comptage, restes, puissances-de-2, demonstration]
adapted_from: null
see_also: ["41901"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110054 ; Всероссийская олимпиада по математике, 2000, 4-й этап, 8 класс, задача 8 (автор Рубанов И.С.)"
  url: "https://problems.ru/view_problem_details_new.php?id=110054"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/110054.html"
---

## Statement

Un pays compte $2000$ villes. Chaque ville est reliée à d'autres villes par des lignes aériennes directes, à double sens, et le nombre de lignes qui partent de chaque ville est une **puissance de deux** ($1$, $2$, $4$, $8$, …).

Pour chaque ville $A$, un statisticien compte les itinéraires qui relient $A$ à une autre ville avec **au plus une correspondance** : un vol direct de $A$ vers une ville $B$, ou deux vols $A \to C \to B$ avec $B \neq A$. Il additionne ensuite les résultats pour les $2000$ villes, et trouve $100\,000$.

Montrer qu'il s'est trompé.

## Hints

1. Combien d'itinéraires directs et combien d'itinéraires avec une correspondance part-il de chaque ville ? Cela dépend de lignes qui partent des autres villes aussi.
2. Compte chaque itinéraire direct à sa ville d'arrivée, et chaque itinéraire avec correspondance dans sa ville de correspondance. Si $x$ lignes partent d'une ville, combien d'itinéraires y sont comptés ?
3. Que peux-tu dire du total modulo $3$ ?
4. Une puissance de quatre, quel reste donne-t-elle dans la division par $3$ ?

## Solution

Soit $x$ le nombre de lignes qui partent d'une ville $V$. Comptons les itinéraires de deux façons, en les « attribuant » à une ville :

- Un vol direct $A \to V$ est attribué à sa ville d'arrivée $V$ : cela fait $x$ itinéraires directs attribués à $V$ (un par ville voisine).
- Un itinéraire $A \to V \to B$ avec une correspondance à $V$ est attribué à la ville de correspondance $V$. Il y a $x$ choix pour $A$ et, une fois $A$ choisie, $x - 1$ choix pour $B \neq A$ : cela fait $x(x - 1)$ itinéraires avec correspondance attribués à $V$.

Chaque itinéraire est attribué exactement une fois, et la ville $V$ se voit attribuer $x + x(x - 1) = x^2$ itinéraires.

Comme $x = 2^{n_V}$ pour une ville $V$, on a $x^2 = 4^{n_V}$. Le total compté par le statisticien est
$$4^{n_1} + 4^{n_2} + \cdots + 4^{n_{2000}}.$$

Regardons ce total modulo $3$. Une puissance de $4$ a pour reste $1$ dans la division par $3$ (car $4 = 3 + 1$, donc $4^n$ est de la forme $1$ plus un multiple de $3$). La somme de $2000$ nombres, chacun de reste $1$, a le même reste que $2000$, soit $2000 = 3 \times 666 + 2$ : le reste est $2$.

Or $100\,000 = 3 \times 33\,333 + 1$ a pour reste $1$. Les restes sont différents : le total ne peut pas être $100\,000$.

**Conclusion.** Le statisticien s'est trompé.

## Going further

Montre que, quel que soit le nombre de lignes de chaque ville, le total du statisticien est la somme des carrés de ces nombres. Pour quels entiers $x$ le carré $x^2$ a-t-il pour reste $1$ dans la division par $3$ ?
