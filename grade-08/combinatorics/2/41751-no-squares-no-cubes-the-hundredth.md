---
id: "41751"
title: "Sans carrés ni cubes, qui est le centième ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [inclusion-exclusion, carres, cubes, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 115450 ; Окружная олимпиада (Москва), 2009, 10 класс, задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=115450"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/115450.html"
---

## Statement

Dans la suite des entiers naturels $1, 2, 3, \ldots$, on raye tous les nombres qui sont des carrés ou des cubes d'entiers.

Quel nombre se trouve à la $100^{\text{e}}$ place parmi les nombres qui restent ?

## Hints

1. Combien de nombres raye-t-on entre $1$ et $100$ ?
2. Attention aux nombres qui sont à la fois des carrés et des cubes.
3. Après $100$, quel est le prochain carré ? Le prochain cube ?

## Solution

Regardons les nombres de $1$ à $100$.

- Les carrés sont $1^2, 2^2, \ldots, 10^2 = 100$ : il y en a $10$.
- Les cubes sont $1^3, 2^3, 3^3, 4^3 = 64$ : il y en a $4$ (car $5^3 = 125 > 100$).
- Deux nombres sont à la fois des carrés et des cubes : $1$ et $64 = 8^2 = 4^3$.

On raye donc $10 + 4 - 2 = 12$ nombres entre $1$ et $100$, et il en reste $88$.

Il faut encore $12$ nombres pour atteindre la $100^{\text{e}}$ place. Après $100$, le prochain carré est $11^2 = 121$ et le prochain cube est $5^3 = 125$. Les nombres $101, 102, \ldots, 112$ ne sont donc pas rayés, et ce sont les places $89$ à $100$.

**Réponse : $112$.**
