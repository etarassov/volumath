---
id: "41652"
title: "Un nombre écrit avec des 1 et des 2, divisible par 2ⁿ"
grade: 9
theme: arithmetic
difficulty: 4
duration_min: 30
tags: [recurrence, divisibilite, puissances-de-deux, chiffres, construction]
adapted_from: null
see_also: []
same_as: ["1011"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73648 ; журнал «Квант», 1971, № 11, задача М113 (автор Ивлев Б.М.). Le problème 1011 en est la version qui demande aussi l'unicité"
  url: "https://problems.ru/view_problem_details_new.php?id=73648"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73648.html"
---

## Statement

Montrer que, pour tout entier naturel $n$, il existe un nombre écrit uniquement avec les chiffres $1$ et $2$, qui a $n$ chiffres et qui est divisible par $2^n$.

Par exemple, $2$ est divisible par $2$, $12$ par $4$, $112$ par $8$, $2\,112$ par $16$.

## Hints

1. Cherchez la règle qui passe de $2$ à $12$, de $12$ à $112$, de $112$ à $2112$ : on ajoute un chiffre à gauche.
2. Si $N$ a $n$ chiffres, que vaut le nombre obtenu en ajoutant un chiffre $c$ devant ? Écrivez-le avec $10^n$.
3. Comme $10^n = 2^n \times 5^n$, factorisez $2^n$ dans la somme. Quand le quotient est-il pair ?

## Solution

On raisonne de proche en proche, en ajoutant un chiffre à gauche.

**Pour $n = 1$ :** le nombre $2$ convient.

**Passage de $n$ à $n + 1$.** Supposons qu'on ait un nombre $N$ de $n$ chiffres, formé de $1$ et de $2$, et divisible par $2^n$ : $N = 2^n q$. Mettons un chiffre $c$ ($1$ ou $2$) devant $N$ : on obtient
$$N' = c \times 10^n + N = c \times 2^n \times 5^n + 2^n q = 2^n \left( c \times 5^n + q \right).$$
Pour que $N'$ soit divisible par $2^{n+1}$, il faut que $c \times 5^n + q$ soit pair. Comme $5^n$ est impair :

- si $q$ est impair, on prend $c = 1$ : $5^n + q$ est une somme de deux impairs, donc pair ;
- si $q$ est pair, on prend $c = 2$ : $2 \times 5^n + q$ est pair.

Dans les deux cas, on peut choisir $c \in \{1, 2\}$ pour que $N'$ soit divisible par $2^{n+1}$, et $N'$ a $n + 1$ chiffres, tous égaux à $1$ ou $2$.

On construit ainsi un nombre pour chaque $n$ :
$$2, \quad 12, \quad 112, \quad 2112, \quad 22112, \ldots$$
$\square$
