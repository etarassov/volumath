---
id: "41262"
title: "Gâteaux dans les boîtes et sur les plateaux"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [diagramme-de-young, demonstration, double-comptage, decomposition]
adapted_from: null
see_also: ["41260", "41261"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111648 ; Турнир городов, 2008/2009 (30-й турнир, осенний тур, базовый вариант, 10-11 классы), задача 1 (автор: Буфетов А.И.)"
  url: "https://problems.ru/view_problem_details_new.php?id=111648"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/111648.html"
---

## Statement

Alice a des gâteaux répartis dans plusieurs boîtes. Elle note combien de gâteaux contient chaque boîte.
Bruno prend un gâteau dans **chaque boîte non vide** et les pose sur un premier plateau. Puis il
recommence : un gâteau dans chaque boîte encore non vide, sur un deuxième plateau, et ainsi de
suite jusqu'à ce que tous les gâteaux soient sur des plateaux. Il note enfin combien de gâteaux
contient chaque plateau.

Montrer que le nombre de valeurs **différentes** parmi les nombres notés par Alice est égal au
nombre de valeurs différentes parmi les nombres notés par Bruno.

(Par exemple, pour des boîtes de $5, 3, 3, 2$ gâteaux, Bruno obtient des plateaux de $4, 4, 3, 1, 1$
gâteaux : trois valeurs différentes de chaque côté.)

## Hints

1. Si Alice a noté $k$ valeurs différentes $n_1 < n_2 < \cdots < n_k$, combien de plateaux Bruno remplit-il ?
2. Le plateau numéro $j$ contient autant de gâteaux qu'il y a de boîtes qui ont au moins $j$ gâteaux. Que se passe-t-il quand $j$ passe de $n_{i-1}$ à $n_{i-1} + 1$, puis jusqu'à $n_i$ ?
3. Pour les plateaux $j$ avec $n_{i-1} < j \leq n_i$, le nombre de boîtes qui ont au moins $j$ gâteaux ne dépend pas de $j$.

## Solution

Soient $n_1 < n_2 < \cdots < n_k$ les $k$ valeurs différentes notées par Alice. Posons $n_0 = 0$.

Bruno remplit le plateau numéro $j$ en prenant un gâteau dans chaque boîte qui en contient au moins
$j$. Le plateau $j$ contient donc
$$p_j = \text{(nombre de boîtes qui ont au moins } j \text{ gâteaux)}.$$
Il y a exactement $n_k$ plateaux, car la plus grosse boîte contient $n_k$ gâteaux.

**Les valeurs de $p_j$.** Prenons $j$ avec $n_{i-1} < j \leq n_i$, où $1 \leq i \leq k$. Une boîte a au
moins $j$ gâteaux si et seulement si elle en a au moins $n_i$ : en effet, aucune boîte n'a un nombre
de gâteaux strictement compris entre $n_{i-1}$ et $n_i$, puisque ces valeurs sont consécutives
parmi les nombres notés. Donc, pour tous ces $j$,
$$p_j = N_i := \text{nombre de boîtes qui ont au moins } n_i \text{ gâteaux}.$$

Ainsi, les $n_i - n_{i-1}$ plateaux numérotés de $n_{i-1} + 1$ à $n_i$ portent tous le même nombre
$N_i$ de gâteaux.

**Ces valeurs sont différentes.** On a $N_1 > N_2 > \cdots > N_k$. En effet, $N_i - N_{i+1}$ est le
nombre de boîtes qui contiennent **exactement** $n_i$ gâteaux, et ce nombre est au moins $1$ puisque $n_i$ est une des
valeurs notées par Alice.

Bruno note donc exactement les $k$ valeurs différentes $N_1 > N_2 > \cdots > N_k$ (chacune $n_i - n_{i-1}$
fois). C'est autant que les valeurs différentes d'Alice.

**Les deux nombres de valeurs différentes sont égaux.**
