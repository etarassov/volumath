---
id: "41540"
title: "Un jeu de dominos qui va jusqu'à 12"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [denombrement, paires, dominos]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 88193 ; Козлова Е.Г., «Сказки и подсказки», задача 261"
  url: "https://problems.ru/view_problem_details_new.php?id=88193"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/88193.html"
---

## Statement

Un jeu de dominos ordinaire contient $28$ dominos. Sur chaque moitié d'un domino est inscrit un nombre de points de $0$ à $6$, et chaque paire de nombres (deux nombres égaux ou différents) apparaît sur exactement un domino.

Combien de dominos contiendrait un jeu dans lequel les nombres de points iraient de $0$ à $12$ ?

## Hints

1. Commence par comprendre pourquoi le jeu ordinaire contient exactement $28$ dominos.
2. Sépare les « doubles » (comme $3$-$3$) des dominos dont les deux moitiés sont différentes.
3. Un domino à moitiés différentes correspond à un choix de deux nombres différents, sans ordre : le domino $2$-$5$ est le même que le domino $5$-$2$.

## Solution

**Vérification sur le jeu ordinaire.** Avec les nombres de $0$ à $6$, il y a $7$ nombres possibles.

- Il y a $7$ doubles : $0$-$0$, $1$-$1$, …, $6$-$6$.
- Pour un domino à moitiés différentes, on choisit deux nombres différents parmi $7$. Il y a $7$ choix pour le premier et $6$ pour le second, soit $42$, mais chaque domino est compté deux fois ($2$-$5$ et $5$-$2$). Il y en a donc $42 : 2 = 21$.

On retrouve bien $7 + 21 = 28$ dominos.

**Le nouveau jeu.** Avec les nombres de $0$ à $12$, il y a $13$ nombres possibles.

- Il y a $13$ doubles.
- Les dominos à moitiés différentes correspondent aux paires de nombres différents : $13 \times 12 : 2 = 78$.

**Réponse.** Le jeu contiendrait $13 + 78 = 91$ dominos.

## Going further

Avec des nombres allant de $0$ à $n - 1$, il y a $n$ doubles et $\frac{n(n-1)}{2}$ autres dominos, soit $\frac{n(n+1)}{2}$ dominos en tout. C'est aussi le nombre de façons de choisir deux nombres parmi $n + 1$ : on peut s'amuser à chercher pourquoi.
