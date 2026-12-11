---
id: "41255"
title: "Toute somme de plus de sept euros avec des billets de 3 et de 5"
grade: 8
theme: arithmetic
difficulty: 2
duration_min: 15
tags: [monnaie, restes, recurrence, construction]
adapted_from: null
see_also: ["41254", "41215", "41253", "41256"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98651 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 1 «Метод математической индукции», § 3 «Индукция в геометрии и комбинаторике»"
  url: "https://problems.ru/view_problem_details_new.php?id=98651"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98651.html"
---

## Statement

Un distributeur ne contient que des billets de $3$ euros et des billets de $5$ euros. Peut-on, avec
ces billets, payer **sans rendre la monnaie** n'importe quelle somme entière d'euros supérieure à $7$ ?

## Hints

1. Essaie les petites sommes : $8$, $9$, $10$, $11$, $12$, $13$. Comment les paie-t-on ?
2. Si tu sais payer une somme $n$, que peux-tu faire pour payer $n + 3$ ?
3. Autre idée : regarde le reste de la somme dans la division par $3$.

## Solution

**Oui, on peut payer toute somme supérieure à $7$.**

*Première méthode : par récurrence.* On paie
$$8 = 3 + 5, \qquad 9 = 3 + 3 + 3, \qquad 10 = 5 + 5 .$$
Si l'on sait payer une somme $n$, on sait payer $n + 3$ en ajoutant un billet de $3$ euros. Les
sommes $8$, $9$, $10$ donnent donc successivement $11, 12, 13, \ldots$ ; $9, 12, 15, \ldots$ ;
$10, 13, 16, \ldots$ : tout entier supérieur ou égal à $8$ est de l'une des trois formes
$8 + 3k$, $9 + 3k$ ou $10 + 3k$.

*Seconde méthode : par le reste.* Soit $n \geq 8$.

- Si $n$ est un multiple de $3$, on utilise seulement des billets de $3$.
- Si $n$ a pour reste $2$ dans la division par $3$, on prend un billet de $5$ ; il reste $n - 5$, multiple de $3$, et $n - 5 \geq 3$.
- Si $n$ a pour reste $1$, on prend deux billets de $5$ ; il reste $n - 10$, multiple de $3$, et $n - 10 \geq 0$ parce que $n \geq 10$ (le plus petit $n \geq 8$ de reste $1$ est $10$).

**Toute somme entière supérieure à $7$ se paie avec des billets de $3$ et de $5$ euros.**

## Going further

Que se passe-t-il pour $7$ ? Quelles sommes **ne** peut-on **pas** payer ? Et avec des billets de $4$
et de $7$ euros ?
