---
id: "41534"
title: "Cent un nombres et leurs translatés"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [denombrement, majoration, differences, ensembles, principe-extremal]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111039 ; Международная математическая олимпиада, 2003, задача 1 (автор Канель-Белов А.Я.)"
  url: "https://problems.ru/view_problem_details_new.php?id=111039"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/111039.html"
---

## Statement

Soit $S = \{1, 2, \ldots, 1\,000\,000\}$ et soit $A$ une partie de $S$ à $101$ éléments. Montrer qu'il existe des éléments $t_1, t_2, \ldots, t_{100}$ de $S$ tels que les ensembles
$$A_j = \{x + t_j \mid x \in A\}, \qquad j = 1, \ldots, 100,$$
soient deux à deux disjoints.

## Hints

1. Quand deux translatés $A_i$ et $A_j$ ont-ils un élément commun ? Écrire une égalité $x + t_i = y + t_j$ avec $x, y \in A$.
2. Soit $D$ l'ensemble des différences $x - y$ avec $x, y \in A$. Combien d'éléments a-t-il, au plus ?
3. Choisir les $t_j$ un par un : à chaque étape, combien de valeurs sont interdites ?

## Solution

**Quand deux translatés se rencontrent.** Les ensembles $A_i$ et $A_j$ ont un élément commun s'il existe $x, y \in A$ avec $x + t_i = y + t_j$, c'est-à-dire $t_i - t_j = y - x$. Soit $D = \{x - y \mid x, y \in A\}$, l'ensemble des différences. Alors
$$A_i \cap A_j = \varnothing \iff t_i - t_j \notin D.$$
Comme $D$ est symétrique ($d \in D \Rightarrow -d \in D$), la condition est la même pour $t_j - t_i$.

**La taille de $D$.** Il y a $101 \times 100 = 10\,100$ différences $x - y$ avec $x \neq y$, et la différence $0$. Donc $D$ a au plus $10\,101$ éléments.

**Choisir les $t_j$ un à un.** On choisit $t_1$ arbitrairement dans $S$. Supposons $t_1, \ldots, t_m$ déjà choisis, avec $m \leqslant 99$. Pour que $t_{m+1}$ convienne, il faut $t_{m+1} \notin t_i + D$ pour chaque $i \leqslant m$. Chacun des ensembles $t_i + D$ a au plus $10\,101$ éléments, donc au plus $10\,101 \times m \leqslant 10\,101 \times 99 = 999\,999$ valeurs de $S$ sont interdites. Or $S$ a $1\,000\,000$ éléments : il reste au moins un choix possible pour $t_{m+1}$.

**Conclusion.** On peut ainsi choisir $t_1, \ldots, t_{100}$ dans $S$, tels que $t_i - t_j \notin D$ pour $i \neq j$ : les ensembles $A_1, \ldots, A_{100}$ sont deux à deux disjoints.
