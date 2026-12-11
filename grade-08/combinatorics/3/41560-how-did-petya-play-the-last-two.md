---
id: "41560"
title: "Neuf joueurs à 4 points au plus, et Pierre qui en a 9"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [tournoi, paires, denombrement, logique]
adapted_from: null
see_also: ["41504", "41563"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116444 ; Московская математическая регата, 2011/12, 11 класс, задача 11.5.3"
  url: "https://problems.ru/view_problem_details_new.php?id=116444"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116444.html"
---

## Statement

Un tournoi d'échecs réunit $12$ joueurs, et chacun joue exactement une partie contre chacun des autres. Une victoire rapporte $1$ point, une partie nulle $0,5$ point, une défaite $0$ point.

À la fin, on constate que $9$ des joueurs ont marqué chacun au plus $4$ points. Pierre, lui, a marqué exactement $9$ points.

Comment Pierre a-t-il joué contre chacun des deux autres joueurs, ceux qui ne font pas partie des $9$ ?

## Hints

1. Les $9$ joueurs en question jouent des parties entre eux. Combien de points se partagent-ils dans ces parties-là ?
2. Compare avec le maximum de $9 \times 4$ points qu'ils peuvent avoir en tout.
3. Que peut-on en déduire de leurs parties contre Pierre ?

## Solution

Appelons « les neuf » les $9$ joueurs qui ont au plus $4$ points chacun. Pierre n'en fait pas partie, puisqu'il a $9$ points.

**Les parties entre les neuf.** Ils jouent entre eux $9 \times 8 : 2 = 36$ parties, qui distribuent $36$ points, tous gagnés par des membres des neuf. Les neuf ont donc au moins $36$ points à eux tous.

**Ils n'ont rien gagné d'autre.** Mais chacun a au plus $4$ points, donc à eux tous ils en ont au plus $9 \times 4 = 36$. Ils ont donc exactement $36$ points, tous gagnés entre eux. Contre les trois autres joueurs, dont Pierre, ils n'ont marqué aucun point : ils ont perdu toutes ces parties.

**Le score de Pierre.** En particulier, Pierre a battu chacun des neuf, ce qui lui fait $9$ points. Comme il a exactement $9$ points, il n'a rien marqué contre les deux autres joueurs.

**Réponse.** Pierre a perdu ses deux parties contre les deux autres joueurs.
