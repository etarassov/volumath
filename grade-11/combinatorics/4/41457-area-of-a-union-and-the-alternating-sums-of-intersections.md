---
id: "41457"
title: "Aire d'une réunion et sommes alternées d'intersections"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [inclusion-exclusion, coefficients-binomiaux, double-comptage, aire, geometrie-combinatoire, demonstration]
adapted_from: null
see_also: ["41456"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 58106 ; Прасолов В.В., «Задачи по планиметрии», МЦНМО, 2001, гл. 21 «Принцип Дирихле», § 3, задача 21.027"
  url: "https://problems.ru/view_problem_details_new.php?id=58106"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/58106.html"
---

## Statement

Dans le plan, on donne $n$ figures. Pour des numéros $i_1, \ldots, i_k$, on note $S_{i_1 \ldots i_k}$ l'aire de l'intersection des figures numéros $i_1, \ldots, i_k$, et $S$ l'aire de la partie du plan recouverte par l'une au moins des figures. Soit $M_k$ la somme de **tous** les nombres $S_{i_1 \ldots i_k}$ (pour tous les ensembles de $k$ numéros).

Démontrer que :

a) $S = M_1 - M_2 + M_3 - \cdots + (-1)^{n+1} M_n$ ;

b) $S \geq M_1 - M_2 + M_3 - \cdots + (-1)^{m+1} M_m$ si $m$ est pair, et $S \leq M_1 - M_2 + M_3 - \cdots + (-1)^{m+1} M_m$ si $m$ est impair.

## Hints

1. Découpe le plan en régions où ce sont toujours les mêmes figures qui recouvrent. Compare, région par région, la contribution à $S$ et celle à chaque $M_k$.
2. Une région recouverte par exactement $j$ figures contribue $\binom{j}{k}$ fois son aire à $M_k$. Il s'agit donc d'étudier $\binom{j}{1} - \binom{j}{2} + \binom{j}{3} - \cdots$
3. Utilise le développement de $(1 - 1)^j$ pour a), et pour b) montre que $\sum_{k=0}^{m} (-1)^k \binom{j}{k} = (-1)^m \binom{j-1}{m}$ à l'aide de la relation de Pascal.

## Solution

Découpons le plan en régions telles que, dans chacune, la liste des figures qui la recouvrent est constante. Considérons une région d'aire $a$ recouverte par exactement $j$ figures. Si $j = 0$, elle ne contribue à rien. Supposons $j \geq 1$.

- Elle contribue $a$ à $S$.
- Elle contribue $\binom{j}{k} \, a$ à $M_k$ (c'est le nombre de façons de choisir $k$ figures parmi les $j$ qui la recouvrent ; pour $k > j$ cela vaut $0$).

Il suffit donc de comparer, pour chaque $j \geq 1$, le nombre $1$ avec les sommes alternées $\binom{j}{1} - \binom{j}{2} + \cdots$ : en additionnant sur toutes les régions, on obtiendra les inégalités et l'égalité demandées.

**a)** D'après la formule du binôme, $0 = (1 - 1)^j = \sum_{k=0}^{j} (-1)^k \binom{j}{k}$, c'est-à-dire
$$\binom{j}{1} - \binom{j}{2} + \binom{j}{3} - \cdots + (-1)^{j+1} \binom{j}{j} = \binom{j}{0} = 1.$$
Chaque région contribue donc $a$ à $M_1 - M_2 + \cdots + (-1)^{n+1} M_n$ (les $M_k$ avec $k > j$ ne contribuent pas), comme à $S$. D'où l'égalité.

**b)** Montrons que, pour $j \geq 1$ et $m \geq 0$,
$$\sum_{k=0}^{m} (-1)^k \binom{j}{k} = (-1)^m \binom{j-1}{m}.$$
Par la relation de Pascal $\binom{j}{k} = \binom{j-1}{k} + \binom{j-1}{k-1}$, la somme est
$$\sum_{k=0}^{m} (-1)^k \left[\binom{j-1}{k} + \binom{j-1}{k-1}\right],$$
où tous les termes se compensent deux à deux (le terme $\binom{j-1}{k}$ avec le signe $(-1)^k$ s'annule avec le terme $\binom{j-1}{k}$ de l'indice $k+1$, de signe $(-1)^{k+1}$), sauf le dernier, $(-1)^m \binom{j-1}{m}$.

On en déduit
$$\sum_{k=1}^{m} (-1)^{k+1} \binom{j}{k} = 1 - (-1)^m \binom{j-1}{m}.$$

- Si $m$ est pair, c'est $1 - \binom{j-1}{m} \leq 1$ : chaque région contribue au plus $a$ à $M_1 - M_2 + \cdots - M_m$, donc cette somme est au plus $S$.
- Si $m$ est impair, c'est $1 + \binom{j-1}{m} \geq 1$ : cette somme est au moins $S$.

C'est exactement l'énoncé de b). $\blacksquare$
