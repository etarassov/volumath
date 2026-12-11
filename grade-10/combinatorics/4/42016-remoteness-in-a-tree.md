---
id: "42016"
title: "L'éloignement d'un sommet dans un arbre et la parité du nombre de sommets"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [graphe, arbre, parite, coloriage, demonstration]
adapted_from: null
see_also: ["42014"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30812 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 34"
  url: "https://problems.ru/view_problem_details_new.php?id=30812"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30812.html"
---

## Statement

Un **arbre** est un ensemble de points (les *sommets*) reliés par des traits (les *arêtes*), de sorte que deux sommets quelconques sont reliés par **un seul chemin** sans sommet répété. La **distance** entre deux sommets est le nombre d'arêtes de ce chemin. L'**éloignement** d'un sommet est la somme des distances de ce sommet à tous les autres sommets.

Montrer que, si un arbre possède deux sommets dont les éloignements diffèrent de $1$, alors le nombre de sommets de l'arbre est **impair**.

## Hints

1. Colorez les sommets en deux couleurs, de façon que deux sommets voisins aient toujours des couleurs différentes. À quoi la parité d'une distance est-elle liée ?
2. Soient $A$ et $B$ les deux sommets. Comparez, pour chaque sommet $X$, les distances $XA$ et $XB$ : quelle est la parité de leur différence ?
3. Faites la somme sur tous les sommets $X$.

## Solution

**Coloriage.** Choisissons un sommet $R$ et colorions en blanc les sommets à distance paire de $R$, en noir ceux à distance impaire. Deux sommets voisins ont des couleurs différentes : si $X$ et $Y$ sont voisins, le chemin de $R$ à l'un passe par l'autre (sinon on formerait deux chemins différents de $R$ au même sommet), donc leurs distances à $R$ diffèrent de $1$. Quand on suit un chemin, les couleurs alternent donc : la distance entre deux sommets est paire si et seulement s'ils sont de la même couleur.

**Les deux sommets.** Soient $A$ et $B$ deux sommets dont les éloignements $e(A)$ et $e(B)$ diffèrent de $1$. Notons $a = d(A, B)$ et $n$ le nombre de sommets.

Pour tout sommet $X$, les nombres $d(X, A)$ et $d(X, B)$ sont tous deux pairs ou tous deux impairs si $A$ et $B$ ont la même couleur, et sont de parités différentes sinon. Dans les deux cas, d'après le coloriage,
$$d(X, A) - d(X, B) \equiv a \pmod 2 .$$
Cela vaut aussi pour $X = A$ (on obtient $0 - a$) et pour $X = B$ (on obtient $a - 0$).

En additionnant sur les $n$ sommets $X$ (le sommet $X$ comptant pour une distance nulle à lui-même) :
$$e(A) - e(B) = \sum_X \bigl(d(X, A) - d(X, B)\bigr) \equiv n \times a \pmod 2 .$$

Si $n$ était pair, on aurait $e(A) - e(B)$ pair, donc différent de $1$ : c'est contraire à l'hypothèse. Donc $n$ est impair.

## Going further

Le même argument montre que, si l'arbre a un nombre pair de sommets, tous les éloignements ont la même parité.
