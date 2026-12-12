---
id: "41633"
title: "Monter et descendre un escalier de dix marches"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, recurrence, fibonacci, escalier, sous-ensembles]
adapted_from: null
see_also: []
same_as: ["13815"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104123 ; кружок ВМШ при 57 школе, 7 класс, 2005/06, занятие 17 («Step by step»), задача 3. Le b) est le problème 13815 ; le a) est propre à cette version. Les deux questions sont inversées par rapport à la source, la descente étant la plus facile"
  url: "https://problems.ru/view_problem_details_new.php?id=104123"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/104123.html"
---

## Statement

a) Léo descend un escalier de $10$ marches. Il saute par-dessus certaines marches (il peut même sauter par-dessus toutes les marches, c'est-à-dire se jeter d'un seul coup de la dixième marche sur le sol). De combien de façons peut-il descendre ?

b) Pour remonter le même escalier, il monte à chaque saut soit d'une marche, soit de deux marches.
De combien de façons peut-il monter l'escalier ?

## Hints

1. a) Une descente est entièrement décrite par l'ensemble des marches sur lesquelles Léo pose le pied. Que peut-il faire avec chaque marche ?
2. b) Pour arriver sur la marche $n$, d'où vient-on au dernier saut ?
3. b) Calculez le nombre de façons pour $1$, $2$, $3$ marches, puis cherchez la règle.

## Solution

**a)** À la descente, Léo part de la marche $10$ et arrive au sol. Une descente est entièrement décrite par
l'ensemble des marches parmi $1, 2, \ldots, 9$ sur lesquelles il pose le pied (la marche $10$ est le départ, le
sol est l'arrivée) : si on connaît cet ensemble, on sait exactement quels sauts il a faits, et réciproquement
tout ensemble est possible puisqu'il peut sauter aussi loin qu'il veut. Chacune des $9$ marches intermédiaires est
« utilisée » ou « sautée » : $2$ choix pour chacune, soit $2^9 = 512$ descentes.

**Léo peut descendre de $512$ façons.**

**b)** Notons $u_n$ le nombre de façons de monter $n$ marches. Le dernier saut est d'une marche (on vient de la
marche $n - 1$) ou de deux marches (on vient de la marche $n - 2$) : ces deux familles de montées sont
différentes et recouvrent tout. Donc
$$u_n = u_{n-1} + u_{n-2}.$$
On a $u_1 = 1$ et $u_2 = 2$ (deux sauts d'une marche, ou un saut de deux). On en déduit :

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $u_n$ | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 | 89 |

**Léo peut monter de $89$ façons.**

(La différence entre a) et b) : en descente, aucune limite, chaque marche se choisit librement ; en montée, les
sauts sont limités à deux marches et les choix ne sont plus indépendants.)
