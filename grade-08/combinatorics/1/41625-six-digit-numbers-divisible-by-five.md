---
id: "41625"
title: "Combien de nombres de six chiffres sont multiples de 5 ?"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 8
tags: [denombrement, principe-multiplicatif, chiffres, multiples]
adapted_from: null
see_also: ["0687", "41626"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60341 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 1, задача 02.007"
  url: "https://problems.ru/view_problem_details_new.php?id=60341"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60341.html"
---

## Statement

Combien existe-t-il de nombres de six chiffres qui sont divisibles par $5$ ?

(Un nombre de six chiffres ne peut pas commencer par $0$.)

## Hints

1. Par quel chiffre peut finir un multiple de $5$ ?
2. Combien de choix pour chacun des six chiffres, en commençant par le premier ?
3. Les choix sont indépendants : on multiplie.

## Solution

Un nombre est divisible par $5$ si et seulement si son dernier chiffre est $0$ ou $5$.

- le premier chiffre ne peut pas être $0$ : $9$ choix ;
- chacun des quatre chiffres suivants est libre : $10$ choix pour chacun ;
- le dernier chiffre est $0$ ou $5$ : $2$ choix.

Par le principe multiplicatif, il y a $9 \times 10^4 \times 2 = 180\,000$ nombres.

**Il y a $180\,000$ nombres de six chiffres divisibles par $5$.**

On peut aussi remarquer que les nombres de six chiffres vont de $100\,000$ à $999\,999$, soit
$900\,000$ nombres, et qu'un nombre sur cinq est un multiple de $5$ : $900\,000 / 5 = 180\,000$.
