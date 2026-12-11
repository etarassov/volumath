---
id: "41260"
title: "Deux façons de compter les mêmes cases"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [double-comptage, diagramme-de-young, somme, demonstration]
adapted_from: null
see_also: ["41261", "41262"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78493 ; Московская математическая олимпиада, 1963 (8-й класс, 2-й тур, задача 1)"
  url: "https://problems.ru/view_problem_details_new.php?id=78493"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78493.html"
---

## Statement

Soient $a_1, a_2, \ldots, a_n$ des entiers strictement positifs. Pour chaque entier $k \geq 1$, on note
$b_k$ le nombre d'indices $i$ tels que $a_i \geq k$.

Montrer que
$$a_1 + a_2 + \cdots + a_n = b_1 + b_2 + b_3 + \cdots$$
(la somme de droite s'arrête dès que $b_k = 0$).

Par exemple, pour les nombres $5, 3, 3, 2$, on trouve $b_1 = 4$, $b_2 = 4$, $b_3 = 3$, $b_4 = 1$,
$b_5 = 1$, et $5 + 3 + 3 + 2 = 13 = 4 + 4 + 3 + 1 + 1$.

## Hints

1. Dessine, pour chaque nombre $a_i$, une rangée de $a_i$ cases. Que représente la somme $a_1 + \cdots + a_n$ ?
2. Aligne les rangées à gauche. Que représente alors $b_k$, dans la colonne numéro $k$ ?
3. Compte les cases du dessin rangée par rangée, puis colonne par colonne.

## Solution

Dessinons un tableau de $n$ rangées, la rangée $i$ contenant $a_i$ cases alignées à gauche.

Pour $5, 3, 3, 2$, cela donne :

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| rangée de $5$ | ■ | ■ | ■ | ■ | ■ |
| rangée de $3$ | ■ | ■ | ■ | | |
| rangée de $3$ | ■ | ■ | ■ | | |
| rangée de $2$ | ■ | ■ | | | |

**Comptage par rangées.** La rangée $i$ contient $a_i$ cases, donc le nombre total de cases est
$a_1 + a_2 + \cdots + a_n$.

**Comptage par colonnes.** La colonne $k$ contient une case dans chaque rangée qui a au moins $k$
cases, c'est-à-dire dans chaque rangée $i$ telle que $a_i \geq k$. Elle contient donc exactement $b_k$
cases. Le nombre total de cases est $b_1 + b_2 + b_3 + \cdots$.

Les deux comptages portent sur le même ensemble de cases :
$$a_1 + a_2 + \cdots + a_n = b_1 + b_2 + b_3 + \cdots .$$

**L'égalité est démontrée.**
