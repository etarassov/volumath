---
id: "41254"
title: "Huit pièces pour payer n'importe quelle somme jusqu'à cent"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [construction, monnaie, decomposition, denombrement]
adapted_from: null
see_also: ["41215", "41255"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 88198 ; Козлова Е.Г., «Сказки и подсказки», задача 266"
  url: "https://problems.ru/view_problem_details_new.php?id=88198"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/88198.html"
---

## Statement

Dans un pays imaginaire, il existe des pièces de $1$, $3$, $5$, $10$, $20$ et $50$ centimes. Quelles
$8$ pièces faut-il prendre pour pouvoir payer, **sans qu'on vous rende la monnaie**, n'importe quelle
somme de $1$ à $100$ centimes ? (On peut prendre plusieurs pièces de même valeur.)

## Hints

1. Sépare le problème en deux : les unités et les dizaines. Avec combien de pièces peut-on payer toutes les sommes de $1$ à $10$ centimes ?
2. Puis cherche des pièces pour payer $10, 20, \ldots, 90$ centimes.
3. Une somme comme $67$ se paie en deux temps : $60$ avec les grosses pièces, $7$ avec les petites.

## Solution

Choisissons les huit pièces
$$1,\ 1,\ 3,\ 5\ \ (\text{les petites}) \qquad\text{et}\qquad 10,\ 10,\ 20,\ 50\ \ (\text{les grosses}).$$

**Les petites pièces.** Avec $1, 1, 3, 5$, on paie toutes les sommes de $0$ à $10$ :
$1$, $2 = 1+1$, $3$, $4 = 3+1$, $5$, $6 = 5+1$, $7 = 5+1+1$, $8 = 5+3$, $9 = 5+3+1$ et
$10 = 5+3+1+1$.

**Les grosses pièces.** Avec $10, 10, 20, 50$, on paie tous les multiples de $10$ de $0$ à $90$ :
$10$, $20$, $30 = 20+10$, $40 = 20+10+10$, $50$, $60 = 50+10$, $70 = 50+20$,
$80 = 50+20+10$, $90 = 50+20+10+10$.

**Toutes les sommes.** Une somme $s$ de $1$ à $100$ s'écrit $s = 10 d + u$ avec $0 \leq u \leq 9$ et
$0 \leq d \leq 10$. Pour $d \leq 9$, on paie $10d$ avec les grosses pièces et $u$ avec les petites ; pour
$s = 100$, on utilise $90$ avec les grosses et $10$ avec les petites.

**On peut prendre les huit pièces $1, 1, 3, 5, 10, 10, 20, 50$.**

## Going further

Ce n'est pas la seule solution : vérifie que $1, 1, 3, 5, 10, 20, 20, 50$ convient aussi.
