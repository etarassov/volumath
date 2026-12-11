---
id: "41644"
title: "Combien de n < 10 000 pour lesquels 2ⁿ − n² est un multiple de 7 ?"
grade: 9
theme: arithmetic
difficulty: 3
duration_min: 25
tags: [denombrement, congruences, periodicite, restes, divisibilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30604 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», Киров, «АСА», 1994, гл. 10 (Делимость-2), задача 018. ERREUR DE LA SOURCE : la réponse imprimée est 2858, ce qui compte aussi n = 10 000 (qui convient) ; pour n < 10 000, comme dans l'énoncé, la réponse est 2857, vérifiée par ordinateur"
  url: "https://problems.ru/view_problem_details_new.php?id=30604"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/30604.html"
---

## Statement

Combien existe-t-il d'entiers naturels $n$ inférieurs à $10\,000$ pour lesquels $2^n - n^2$ est divisible par $7$ ?

## Hints

1. Regardez les restes de $2^n$ dans la division par $7$ : que remarquez-vous ?
2. Même question pour $n^2$ : de quoi dépend le reste ?
3. Les deux restes dépendent du reste de $n$ modulo $3$ et modulo $7$. Quelle est la période commune ?

## Solution

**Les restes de $2^n$ modulo $7$.** On a $2^1 = 2$, $2^2 = 4$, $2^3 = 8 \equiv 1$, puis tout recommence : le reste vaut $2, 4, 1$ selon que $n$ est congru à $1, 2, 0$ modulo $3$.

**Les restes de $n^2$ modulo $7$.** Ils ne dépendent que du reste de $n$ modulo $7$ :

| $n$ modulo $7$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $n^2$ modulo $7$ | 0 | 1 | 4 | 2 | 2 | 4 | 1 |

**Les cas qui conviennent.** On veut que les deux restes soient égaux.

- $2^n \equiv 2$ (si $n \equiv 1$ modulo $3$) et $n^2 \equiv 2$ (si $n \equiv 3$ ou $4$ modulo $7$) : on trouve $n \equiv 10$ ou $n \equiv 4$ modulo $21$.
- $2^n \equiv 4$ (si $n \equiv 2$ modulo $3$) et $n^2 \equiv 4$ (si $n \equiv 2$ ou $5$ modulo $7$) : $n \equiv 2$ ou $n \equiv 5$ modulo $21$.
- $2^n \equiv 1$ (si $n \equiv 0$ modulo $3$) et $n^2 \equiv 1$ (si $n \equiv 1$ ou $6$ modulo $7$) : $n \equiv 15$ ou $n \equiv 6$ modulo $21$.

(Chaque fois, deux congruences modulo $3$ et modulo $7$ se résument en une seule modulo $21$.)

Donc $2^n - n^2$ est divisible par $7$ si et seulement si $n$ a, modulo $21$, l'un des **six** restes $2, 4, 5, 6, 10, 15$.

**Le décompte.** Comme $9\,999 = 21 \times 476 + 3$, les entiers $1, \ldots, 9\,996$ forment $476$ paquets complets de $21$ entiers consécutifs, soit $476 \times 6 = 2\,856$ solutions. Restent $9\,997$, $9\,998$, $9\,999$, de restes $1, 2, 3$ modulo $21$ : seul $9\,998$ (reste $2$) convient.

**Il y a $2\,856 + 1 = 2\,857$ entiers qui conviennent.**

(Le livre annonce $2\,858$ : c'est le résultat pour $n \leq 10\,000$, puisque $10\,000 \equiv 4$ modulo $21$ convient aussi.)
