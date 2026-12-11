---
id: "41832"
title: "Un ami, un ennemi, et deux clubs neutres"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, cycle, parite, construction, partition]
adapted_from: null
see_also: ["41901", "41833"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31070 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 2"
  url: "https://problems.ru/view_problem_details_new.php?id=31070"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31070.html"
---

## Statement

Dans un club, chaque membre a **exactement un ami et exactement un ennemi** dans le club (amitié et inimitié sont réciproques).

a) Montrer que le nombre de membres est pair.

b) Montrer qu'on peut répartir les membres en deux clubs « neutres », c'est-à-dire sans aucun ami ni ennemi à l'intérieur de chaque club.

## Hints

1. a) Que dire de l'ami de l'ami d'un membre ?
2. b) Trace un trait plein entre amis et un trait pointillé entre ennemis. Pars d'un membre et suis alternativement un trait plein, un trait pointillé, un trait plein... Où arrives-tu ?
3. b) Dans une boucle de ce genre, mets les membres alternativement dans le club 1 et le club 2.

## Solution

**a)** L'ami de l'ami d'un membre est lui-même. Les membres se regroupent donc en **paires d'amis** : chaque membre appartient à une paire et une seule. Le nombre de membres est un nombre de paires multiplié par $2$ : il est pair.

**b)** Dessinons un point par membre, un trait **plein** entre deux amis, un trait **pointillé** entre deux ennemis. De chaque point partent exactement deux traits : un plein et un pointillé.

Partons d'un membre $M_1$ et suivons son trait plein jusqu'à $M_2$, puis le trait pointillé de $M_2$ jusqu'à $M_3$, puis le trait plein de $M_3$, et ainsi de suite en alternant. Comme il n'y a qu'un nombre fini de membres, on finit par retomber sur un membre déjà visité ; et le premier à être revisité est forcément $M_1$ (chaque membre a un seul trait plein et un seul trait pointillé : si on arrivait à un autre membre déjà vu, il aurait déjà utilisé son trait de ce type). On obtient une **boucle** $M_1, M_2, \ldots, M_k$ où les traits sont alternativement pleins et pointillés ; comme on revient à $M_1$ en alternant, $k$ est pair.

Chaque membre se trouve dans une seule boucle de ce type, et les boucles ne se coupent pas. Dans chaque boucle, mettons les membres $M_1, M_3, M_5, \ldots$ dans le club 1 et $M_2, M_4, M_6, \ldots$ dans le club 2. Les deux voisins d'un membre dans sa boucle (son ami et son ennemi) sont alors dans l'**autre** club : aucun ami ni ennemi d'un membre n'est dans son propre club.

**Conclusion :** les deux clubs sont neutres.
