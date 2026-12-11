---
id: "41504"
title: "Deux garçons et quatre filles dans un tournoi d'échecs"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [tournoi, paires, denombrement, raisonnement-par-l-absurde]
adapted_from: null
see_also: ["41563", "41560"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 64948 ; Окружная олимпиада (Москва), 2014, 9 класс, задача 9.1"
  url: "https://problems.ru/view_problem_details_new.php?id=64948"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64948.html"
---

## Statement

Six personnes, deux garçons et quatre filles, ont participé à un tournoi d'échecs où chacun a joué exactement une partie contre chacun des autres. Une victoire rapporte $1$ point, une partie nulle $0,5$ point, une défaite $0$ point.

À la fin du tournoi, les garçons peuvent-ils avoir marqué, à eux deux, deux fois plus de points que les quatre filles réunies ?

## Hints

1. Combien de parties ont été jouées ? Combien de points ont été distribués en tout ?
2. Combien de points un joueur peut-il marquer au maximum ?
3. Les deux garçons ont joué l'un contre l'autre.

## Solution

**Le total des points.** Chaque partie distribue exactement $1$ point en tout ($1 + 0$ ou $0,5 + 0,5$). Le nombre de parties est le nombre de paires de joueurs : $6 \times 5 : 2 = 15$. Il y a donc $15$ points distribués en tout.

**Si les garçons avaient deux fois plus que les filles.** Notons $G$ les points des garçons et $F$ ceux des filles. On aurait $G + F = 15$ et $G = 2F$, donc $3F = 15$, $F = 5$ et $G = 10$.

**C'est impossible.** Chaque joueur joue $5$ parties, il marque donc au plus $5$ points. Pour que les deux garçons totalisent $10$ points, il faudrait que chacun en marque exactement $5$, c'est-à-dire que chacun gagne toutes ses parties. Mais les deux garçons ont joué l'un contre l'autre, et dans cette partie au moins l'un d'eux n'a pas gagné : il a perdu ou fait nulle.

**Réponse.** Non, c'est impossible.

## Going further

Le même raisonnement montre que les deux garçons ne peuvent pas dépasser $9$ points à eux deux : $5$ pour l'un, $4$ pour l'autre au mieux. Et $9$ est possible si les deux garçons battent toutes les filles.
