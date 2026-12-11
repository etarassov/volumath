---
id: "41629"
title: "Deux familles de nombres de cinq chiffres : laquelle est la plus grande ?"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [denombrement, principe-multiplicatif, chiffres, comparaison]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 103802 ; Математический праздник, 1996, 6 класс, задача 3 (автор Васильев Н.Б.)"
  url: "https://problems.ru/view_problem_details_new.php?id=103802"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/103802.html"
---

## Statement

Parmi les nombres de cinq chiffres, y en a-t-il plus

- de ceux qui ne sont pas divisibles par $5$,
- ou de ceux dont ni le premier ni le deuxième chiffre (en lisant de gauche à droite) n'est un $5$ ?

## Hints

1. Comptez chaque famille séparément, avec le principe multiplicatif.
2. Un nombre n'est pas divisible par $5$ si son dernier chiffre n'est ni $0$ ni $5$.
3. Attention au premier chiffre, qui ne peut pas être $0$.

## Solution

**Première famille** (non divisibles par $5$). Le premier chiffre a $9$ choix ($1$ à $9$), les trois suivants
$10$ choix chacun, et le dernier chiffre doit différer de $0$ et de $5$ : $8$ choix. Il y en a

$$9 \times 10 \times 10 \times 10 \times 8 = 72\,000 .$$

**Seconde famille** (ni le premier ni le deuxième chiffre n'est $5$). Le premier chiffre est pris parmi
$1, 2, 3, 4, 6, 7, 8, 9$ : $8$ choix. Le deuxième est pris parmi tous les chiffres sauf $5$ : $9$ choix. Les trois
derniers sont libres : $10 \times 10 \times 10$. Il y en a

$$8 \times 9 \times 10 \times 10 \times 10 = 72\,000 .$$

**Les deux familles ont autant de nombres : $72\,000$ chacune.**
