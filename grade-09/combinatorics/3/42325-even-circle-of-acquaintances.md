---
id: "42325"
title: "Un cercle de convives en nombre pair"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, cycle, parite, principe-extremal, principe-des-tiroirs]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116409 ; Турнир городов, 31-й, 2009/10, весенний тур, базовый вариант, 8-9 класс, задача 4 (фольклор)"
  url: "https://problems.ru/view_problem_details_new.php?id=116409"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116409.html"
---

## Statement

Parmi les participants d'une olympiade, chacun connaît au moins trois autres participants (« se connaître » est réciproque). Montrer qu'on peut choisir un groupe d'un **nombre pair** de participants (plus de deux) et les asseoir autour d'une table ronde de sorte que chacun connaisse ses deux voisins.

## Hints

1. Construisez une file de participants où chacun connaît le suivant, et la plus longue possible. Que peut-on dire du dernier participant de la file ?
2. Le dernier connaît au moins trois personnes, qui sont toutes dans la file. Regardez leurs positions dans la file.
3. Parmi trois nombres, deux ont toujours la même parité.

## Solution

Formons une file de participants $P_1, P_2, \ldots, P_m$, tous différents, où chacun connaît le suivant, et choisissons-la **la plus longue possible**.

Le dernier participant $P_m$ connaît au moins trois personnes. Toutes sont dans la file : sinon on pourrait prolonger la file en ajoutant une personne qu'il connaît et qui n'y est pas, contre le choix de la file la plus longue. Ces trois personnes sont donc $P_i, P_j, P_k$ avec $i < j < k < m$.

Parmi les trois numéros $i, j, k$, deux ont la même parité ; notons-les $p < q$. Alors $q - p$ est un nombre pair, au moins $2$.

Asseyons autour de la table, dans cet ordre, $P_p, P_{p+1}, \ldots, P_q$, puis $P_m$. Chacun connaît le suivant :

- $P_t$ connaît $P_{t+1}$ pour $p \leq t < q$, par construction de la file ;
- $P_q$ connaît $P_m$ et $P_m$ connaît $P_p$, car ce sont deux des trois connaissances de $P_m$.

Le groupe compte $(q - p + 1) + 1 = q - p + 2$ personnes, c'est un nombre **pair**, au moins $4$. Chacun connaît ses deux voisins. $\blacksquare$
