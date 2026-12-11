---
id: "41648"
title: "Six musiciens veulent s'écouter tous les uns les autres"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, double-comptage, minimum, construction, maximum]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97857 ; Турнир городов, 6-й, 1984/1985, осенний тур, основной вариант, 7-8 и 9-10 классы, задача 4 (автор: фольклор)"
  url: "https://problems.ru/view_problem_details_new.php?id=97857"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97857.html"
---

## Statement

Six musiciens se retrouvent pour un festival de musique de chambre. À chaque concert, certains musiciens jouent et les autres les écoutent dans la salle.

Combien faut-il de concerts, au minimum, pour que chacun des six musiciens ait pu écouter (depuis la salle) chacun des cinq autres ?

## Hints

1. Combien y a-t-il d'« écoutes » à réaliser en tout ? Une écoute, c'est un couple (musicien qui écoute, musicien qui joue).
2. Si $p$ musiciens jouent à un concert, combien d'écoutes ce concert réalise-t-il ?
3. Pour quelle valeur de $p$ ce nombre est-il le plus grand ?
4. Cherchez ensuite une organisation avec le nombre minimal de concerts.

## Solution

**Il faut au moins $4$ concerts.** Chaque musicien doit écouter les $5$ autres : il y a $6 \times 5 = 30$ « écoutes » à réaliser (un couple ordonné : celui qui écoute, celui qui joue).

Si $p$ musiciens jouent à un concert, les $6 - p$ autres écoutent chacun les $p$ qui jouent, d'où $p(6 - p)$ écoutes :

| $p$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $p(6-p)$ | 0 | 5 | 8 | 9 | 8 | 5 | 0 |

Un concert réalise donc au plus $9$ écoutes. Avec $3$ concerts, on aurait au plus $27 < 30$ écoutes : ce n'est pas assez.

**$4$ concerts suffisent.** Numérotons les musiciens de $1$ à $6$ et faisons jouer :

- concert 1 : $4, 5, 6$ ;
- concert 2 : $2, 3, 6$ ;
- concert 3 : $1, 3, 5$ ;
- concert 4 : $1, 2, 4$.

Vérifions que chacun écoute chacun. Dans cette organisation, chaque musicien joue dans exactement deux concerts, et deux musiciens distincts ne jouent jamais dans les deux mêmes concerts (les six paires de concerts $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{2,3\}$, $\{2,4\}$, $\{3,4\}$ correspondent aux six musiciens $6, 5, 4, 3, 2, 1$). Donc, pour $i \neq j$, il existe un concert où $j$ joue et où $i$ ne joue pas : $i$ l'écoute depuis la salle.

**Il faut $4$ concerts.**
