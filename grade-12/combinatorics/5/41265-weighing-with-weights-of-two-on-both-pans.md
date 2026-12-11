---
id: "41265"
title: "Peser avec des poids 1, 2, 4, … sur les deux plateaux"
grade: 12
theme: combinatorics
difficulty: 5
duration_min: 50
tags: [denombrement, recurrence, fibonacci, puissances-de-deux, balance]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98344 ; Турнир городов, 1996/1997 (18-й турнир, весенний тур, основной вариант, 8-9 классы), задача 7 (авторы: Шаповалов А.В., Кулаков А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98344"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98344.html"
---

## Statement

On dispose de dix poids de $1, 2, 4, \ldots, 512$ grammes (les puissances de $2$ de $2^0$ à $2^9$), un
de chaque sorte. On pèse un objet sur une balance à deux plateaux, l'objet sur le plateau de gauche,
et l'on peut poser les poids sur **les deux plateaux**. Une *façon de peser* est un choix, pour chaque
poids, de son plateau (gauche, droite) ou de son absence, qui équilibre la balance.

1. Montrer qu'aucun objet ne peut être pesé de plus de $89$ façons différentes.
2. Donner un exemple d'objet pesable d'exactement $89$ façons.

## Hints

1. Pour un poids total donné $P$, une façon de peser est un choix de $\varepsilon_0, \ldots, \varepsilon_9 \in \{-1, 0, 1\}$ tels que $\sum \varepsilon_i 2^i = P$. Que dire de $\varepsilon_0$ si $P$ est pair ? S'il est impair ?
2. Note $w(n, P)$ le nombre de façons de peser $P$ avec les poids $1, 2, \ldots, 2^n$. Exprime $w(n, P)$ à l'aide de $w(n-1, \cdot)$.
3. Dans la formule de récurrence pour $P$ impair, deux entiers consécutifs interviennent. L'un est pair : que se passe-t-il pour lui ?
4. Pour la question 2, essaie $P = 171$ et calcule à la main les valeurs dont tu as besoin, en commençant par les petits $n$.

## Solution

Notons $w(n, P)$ le nombre de façons de peser un objet de $P$ grammes avec les poids
$1, 2, 4, \ldots, 2^n$, c'est-à-dire le nombre de $(\varepsilon_0, \ldots, \varepsilon_n) \in \{-1, 0, 1\}^{n+1}$
avec $\varepsilon_0 + 2\varepsilon_1 + \cdots + 2^n \varepsilon_n = P$ (on lit $\varepsilon_i = 1$ : poids sur le plateau opposé
à l'objet ; $-1$ : sur le même plateau ; $0$ : non utilisé). On notera $M_n$ le maximum de $w(n, P)$ quand $P$ varie.

**Deux règles.** Soit $n \geq 1$.

- *(P pair)* Tous les poids sauf le poids $1$ sont pairs, donc $\varepsilon_0 = 0$. En divisant tout par $2$, il reste à peser $\frac{P}{2}$ avec les poids $1, 2, \ldots, 2^{n-1}$ : $w(n, P) = w(n-1, \frac{P}{2})$.
- *(P impair)* Le poids $1$ est utilisé : $\varepsilon_0 = 1$ ou $\varepsilon_0 = -1$. Il reste à peser $P - 1$ ou $P + 1$ avec les poids $2, \ldots, 2^n$, soit, en divisant par $2$, $\frac{P-1}{2}$ ou $\frac{P+1}{2}$ avec $1, \ldots, 2^{n-1}$ : $w(n, P) = w\left(n-1, \frac{P-1}{2}\right) + w\left(n-1, \frac{P+1}{2}\right)$.

Pour $n = 0$ : $w(0, P) = 1$ si $P \in \{-1, 0, 1\}$ et $0$ sinon. Donc $M_0 = 1$, et $M_1 = 2$ (par exemple $w(1, 1) = 2$ : $1 = 1 = 2 - 1$ ; et la règle impair donne $w(1, P) \leq 2$).

**1. Une borne.** Soit $n \geq 2$. Montrons que $M_n \leq M_{n-1} + M_{n-2}$.

- Si $P$ est pair : $w(n, P) = w(n-1, \frac{P}{2}) \leq M_{n-1}$.
- Si $P$ est impair : $w(n, P) = w(n-1, A) + w(n-1, A + 1)$ avec $A = \frac{P-1}{2}$. Parmi $A$ et $A + 1$, l'un est pair, disons $B$. Par la règle (P pair), $w(n-1, B) = w(n-2, \frac{B}{2}) \leq M_{n-2}$ ; l'autre terme est au plus $M_{n-1}$.

Dans les deux cas $w(n, P) \leq M_{n-1} + M_{n-2}$. On en déduit
$$M_2 \leq 3,\ M_3 \leq 5,\ M_4 \leq 8,\ M_5 \leq 13,\ M_6 \leq 21,\ M_7 \leq 34,\ M_8 \leq 55,\ M_9 \leq 89 .$$
Avec dix poids ($n = 9$), aucun objet ne se pèse de plus de $89$ façons.

**2. Un exemple.** Prenons $P = 171$. Calculons avec les règles, de proche en proche :

| $n$ | valeurs |
|---|---|
| $0$ | $w(0, 0) = 1$, $w(0, 1) = 1$ |
| $1$ | $w(1, 1) = w(0, 0) + w(0, 1) = 2$ ; $w(1, 0) = 1$ |
| $2$ | $w(2, 1) = w(1, 0) + w(1, 1) = 3$ ; $w(2, 2) = w(1, 1) = 2$ |
| $3$ | $w(3, 2) = w(2, 1) = 3$ ; $w(3, 3) = w(2, 1) + w(2, 2) = 5$ |
| $4$ | $w(4, 5) = w(3, 2) + w(3, 3) = 8$ ; $w(4, 6) = w(3, 3) = 5$ |
| $5$ | $w(5, 10) = w(4, 5) = 8$ ; $w(5, 11) = w(4, 5) + w(4, 6) = 13$ |
| $6$ | $w(6, 21) = w(5, 10) + w(5, 11) = 21$ ; $w(6, 22) = w(5, 11) = 13$ |
| $7$ | $w(7, 42) = w(6, 21) = 21$ ; $w(7, 43) = w(6, 21) + w(6, 22) = 34$ |
| $8$ | $w(8, 85) = w(7, 42) + w(7, 43) = 55$ ; $w(8, 86) = w(7, 43) = 34$ |
| $9$ | $w(9, 171) = w(8, 85) + w(8, 86) = 55 + 34 = 89$ |

**Un objet de $171$ grammes se pèse d'exactement $89$ façons, et c'est le maximum.**

## Going further

Les nombres $1, 2, 3, 5, 8, 13, 21, \ldots$ qui apparaissent sont ceux de la suite de Fibonacci. Pourquoi la
même suite apparaît-elle, dans le cas le plus favorable, à chaque étape ?
