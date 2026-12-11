---
id: "41266"
title: "Deux sommes de parties entières qui comptent les mêmes couples"
grade: 12
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [double-comptage, partie-entiere, logarithme, demonstration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97790 ; Турнир городов, 1982/1983 (4-й турнир, вариант 9-10 классы), задача 1 (автор: Кисиль В.В.) ; журнал «Квант», 1983"
  url: "https://problems.ru/view_problem_details_new.php?id=97790"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97790.html"
---

## Statement

Montrer que, pour tout entier $n \geq 2$,
$$\lfloor \sqrt{n} \rfloor + \lfloor \sqrt[3]{n} \rfloor + \cdots + \lfloor \sqrt[n]{n} \rfloor = \lfloor \log_2 n \rfloor + \lfloor \log_3 n \rfloor + \cdots + \lfloor \log_n n \rfloor .$$

($\lfloor a \rfloor$ désigne la partie entière du réel $a$.)

## Hints

1. Pour un réel $a \geq 1$, la partie entière $\lfloor a \rfloor$ compte quelque chose : les entiers $k$ tels que $1 \leq k \leq a$. Lesquels, si $a = \sqrt[m]{n}$ ?
2. Considère l'ensemble des couples $(k, m)$ d'entiers compris entre $1$ et $n$ tels que $k^m \leq n$. Compte-les de deux façons.
3. N'oublie pas les couples avec $k = 1$ et ceux avec $m = 1$ : ils n'apparaissent pas dans les sommes de l'énoncé.

## Solution

Soit $E$ l'ensemble des couples $(k, m)$ d'entiers compris entre $1$ et $n$ tels que $k^m \leq n$.

**Premier comptage : par $m$.** Pour $m$ fixé, la condition $k^m \leq n$ équivaut à $k \leq \sqrt[m]{n}$.
Le nombre d'entiers $k \geq 1$ vérifiant $k \leq \sqrt[m]{n}$ est $\lfloor \sqrt[m]{n} \rfloor$ (et il est au plus $n$,
donc la condition $k \leq n$ est automatique). Donc
$$|E| = \lfloor \sqrt[1]{n} \rfloor + \lfloor \sqrt[2]{n} \rfloor + \cdots + \lfloor \sqrt[n]{n} \rfloor = n + \lfloor \sqrt{n} \rfloor + \cdots + \lfloor \sqrt[n]{n} \rfloor,$$
car $\lfloor \sqrt[1]{n} \rfloor = n$.

**Second comptage : par $k$.**

- Pour $k = 1$ : $1^m = 1 \leq n$ pour tout $m$ de $1$ à $n$ : $n$ couples.
- Pour $k \geq 2$ : $k^m \leq n$ équivaut à $m \leq \log_k n$. Le nombre d'entiers $m \geq 1$ vérifiant cela est $\lfloor \log_k n \rfloor$ (au plus $n$ car $k^m \geq 2^m > m$, donc la condition $m \leq n$ est automatique).

Donc
$$|E| = n + \lfloor \log_2 n \rfloor + \lfloor \log_3 n \rfloor + \cdots + \lfloor \log_n n \rfloor .$$

En égalant les deux expressions de $|E|$ et en retirant $n$ de chaque côté, on obtient l'égalité demandée.

**L'égalité est démontrée.**

*Vérification pour $n = 8$.* À gauche, $\lfloor \sqrt{8} \rfloor = 2$, $\lfloor \sqrt[3]{8} \rfloor = 2$, et les cinq racines suivantes ($m = 4, \ldots, 8$) ont une partie entière égale à $1$ : la somme vaut $2 + 2 + 5 = 9$. À droite, $\lfloor \log_2 8 \rfloor = 3$, $\lfloor \log_3 8 \rfloor = 1$, $\lfloor \log_4 8 \rfloor = 1$, et les quatre termes suivants ($k = 5, \ldots, 8$) valent aussi $1$ : la somme vaut $3 + 1 + 1 + 4 = 9$.
