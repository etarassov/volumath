---
id: "41903"
title: "Six joueurs, une partie chacun contre chacun"
grade: 8
theme: combinatorics
difficulty: 1
duration_min: 10
tags: [tournoi, double-comptage, graphe, denombrement]
adapted_from: null
see_also: ["13604", "41404", "41913"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 88117 ; книга Козлова Е.Г. «Сказки и подсказки», задача 185"
  url: "https://problems.ru/view_problem_details_new.php?id=88117"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/88117.html"
---

## Statement

Six joueurs d'échecs participent à un tournoi. Chaque participant joue exactement une partie contre chacun des cinq autres. Une victoire rapporte $1$ point, une partie nulle $\text{0,5}$ point à chaque joueur, une défaite $0$ point.

a) Combien de parties ont été jouées en tout ?

b) Combien de parties chaque participant a-t-il jouées ?

c) Combien de points ont marqué tous les joueurs ensemble ?

## Hints

1. Pour la question b, regarde un joueur : contre qui joue-t-il ?
2. Pour la question a, additionne les nombres de parties de chaque joueur. Chaque partie est alors comptée plusieurs fois : combien ?
3. Pour la question c, combien de points sont distribués à l'issue d'une seule partie, qu'elle soit nulle ou non ?

## Solution

**b)** Chaque joueur affronte les $5$ autres, une fois chacun : il joue $5$ parties.

**a)** Si l'on additionne les parties jouées par chacun des $6$ joueurs, on trouve $6 \times 5 = 30$. Mais chaque partie a été comptée **deux fois**, une fois pour chacun de ses deux joueurs. Il y a donc $30 \div 2 = 15$ parties.

**c)** Dans une partie, le total des points distribués est toujours $1$ : $1 + 0$ si quelqu'un gagne, $\text{0,5} + \text{0,5}$ si la partie est nulle. Avec $15$ parties, on obtient $15$ points au total.

**Conclusion.** Il y a eu $15$ parties, chaque joueur en a joué $5$, et les joueurs ont marqué $15$ points ensemble.

## Going further

Avec $n$ joueurs, on trouve de la même façon $\frac{n(n-1)}{2}$ parties. Refais le calcul pour $10$ joueurs.
