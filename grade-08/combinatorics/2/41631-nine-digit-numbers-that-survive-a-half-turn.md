---
id: "41631"
title: "Neuf chiffres, un demi-tour de la feuille : le nombre ne change pas"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, principe-multiplicatif, chiffres, symetrie]
adapted_from: null
see_also: []
same_as: ["0383"]
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78175 ; Московская математическая олимпиада, 22-я, 1959, 8 и 9 классы, 1 тур, задача 2. Même problème que 0383, ici avec un corrigé au niveau de la 4e"
  url: "https://problems.ru/view_problem_details_new.php?id=78175"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78175.html"
---

## Statement

On écrit un nombre sur une feuille de papier, puis on retourne la feuille d'un demi-tour (on la tourne de
$180$ degrés dans son plan).

Les chiffres $0$, $1$ et $8$ restent les mêmes, les chiffres $6$ et $9$ s'échangent, et les autres chiffres ne
veulent plus rien dire.

Combien existe-t-il de nombres de neuf chiffres qui, après ce demi-tour, se lisent exactement de la même façon ?

## Hints

1. Faites le demi-tour sur un exemple : le premier chiffre devient le dernier, mais retourné.
2. Le chiffre du milieu doit se retrouver à la même place : lesquels peuvent convenir ?
3. Dès qu'on a choisi les quatre premiers chiffres, le reste est forcé.

## Solution

Numérotons les positions $1$ à $9$ de gauche à droite. Après le demi-tour, le chiffre en position $i$ passe en
position $10 - i$, en étant retourné. Pour que le nombre ne change pas, il faut donc que le chiffre en position
$10 - i$ soit le retourné de celui en position $i$.

- **Position $5$ (au milieu).** Elle est sa propre image : son chiffre doit rester le même quand on le retourne,
  c'est $0$, $1$ ou $8$ : $3$ choix.
- **Positions $1$ à $4$.** On peut y mettre l'un des cinq chiffres $0, 1, 8, 6, 9$, et alors le chiffre de la position
  symétrique est imposé ($0, 1, 8$ se retrouvent tels quels, $6$ appelle $9$ et $9$ appelle $6$).
  Mais le premier chiffre ne peut pas être $0$ : $4$ choix pour lui, puis $5$ choix pour chacun des positions $2, 3, 4$.
- Les positions $6$ à $9$ sont alors imposées.

Par le principe multiplicatif, on obtient $4 \times 5 \times 5 \times 5 \times 3 = 1\,500$ nombres.

**Il y a $1\,500$ nombres de neuf chiffres qui ne changent pas par demi-tour.**
