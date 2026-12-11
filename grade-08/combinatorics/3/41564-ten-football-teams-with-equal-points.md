---
id: "41564"
title: "Dix équipes de football à égalité de points"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [tournoi, paires, majoration, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116856 ; Окружная олимпиада (Москва), 2012, 8 класс, задача 8.5"
  url: "https://problems.ru/view_problem_details_new.php?id=116856"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/116856.html"
---

## Statement

Dix équipes de football ont disputé un championnat où chaque équipe a rencontré chacune des autres exactement une fois. Une victoire rapporte $3$ points, un match nul $1$ point, une défaite $0$ point.

À la fin, toutes les équipes ont exactement le même nombre de points, $x$.

Quelle est la plus grande valeur possible de $x$ ?

## Hints

1. Combien de matchs ont été joués ? Combien de points un match distribue-t-il en tout ?
2. Le total de points du championnat est au plus $3$ fois le nombre de matchs. Qu'en déduis-tu pour $10x$ ?
3. Pour un exemple, range les équipes en cercle et groupe-les par paires de voisines.

## Solution

**Une majoration.** Le nombre de matchs est le nombre de paires d'équipes : $10 \times 9 : 2 = 45$. Un match gagné distribue $3$ points, un match nul en distribue $2$. Au total, il y a au plus $45 \times 3 = 135$ points.

Comme les $10$ équipes ont chacune $x$ points, $10x \leq 135$, donc $x \leq 13,5$. Comme $x$ est un entier, $x \leq 13$.

**Un exemple avec $x = 13$.** Plaçons les dix équipes en cercle et regroupons-les en $5$ paires de voisines : $P_1, P_2, P_3, P_4, P_5$, dans le sens des aiguilles d'une montre. On décide :

- les deux équipes d'une même paire font match nul ;
- chaque équipe de la paire $P_i$ bat les quatre équipes des deux paires qui suivent, $P_{i+1}$ et $P_{i+2}$ (en revenant à $P_1$ après $P_5$) ;
- elle perd donc contre les quatre équipes des paires $P_{i+3}$ et $P_{i+4}$, c'est-à-dire des deux paires qui la précèdent.

Ces règles sont cohérentes : si la paire $P_i$ bat la paire $P_j$, alors $P_j$ est deux crans au plus devant $P_i$, donc $P_i$ est trois ou quatre crans devant $P_j$, et $P_j$ perd bien contre $P_i$.

Chaque équipe obtient alors $1$ point pour le nul et $4 \times 3 = 12$ points pour ses quatre victoires : $13$ points.

**Réponse.** La plus grande valeur possible est $x = 13$.
