---
id: "42226"
title: "Le jeu de l'archipel : Olya peut toujours gagner"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [jeu, strategie-gagnante, graphe, appariement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116261 ; олимпиада Название Турнир городов Турнир Дата 2009/2010 Номер 31 вариант Вариант осенний тур, сложный вариант, 8-9 класс Задача Номер 7 ; олимпиада Название Турнир городов Турнир Дата 2009/2010 Номер 31 вариант Вариант осенний тур, сложный вариант, 10-11 класс Задача Номер 6"
  url: "https://problems.ru/view_problem_details_new.php?id=116261"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116261.html"
---
## Statement

Olya et Maxime voyagent dans un archipel de $2009$ îles, dont certaines sont reliées par des lignes de bateau (dans les deux sens). Ils jouent pendant leur voyage.

D'abord, Olya choisit l'île où ils arrivent. Ensuite, ils voyagent ensemble en bateau, et chacun à son tour choisit une île où ils ne sont pas encore allés et qui est reliée par un bateau à l'île où ils se trouvent (Maxime commence). Celui qui ne peut plus choisir d'île a perdu.

Montrer qu'Olya peut s'arranger pour gagner.

## Hints

1. Regroupe les îles en paires reliées par une ligne de bateau, de façon à avoir le plus de paires possible. Une île peut rester seule. Pourquoi y en a-t-il forcément une qui reste seule ?
2. Olya arrive sur une île qui est restée seule. Quand Maxime va sur une île d'une paire, que peut répondre Olya ?
3. Pourquoi Maxime ne peut-il jamais aller sur une île seule ? Suppose qu'il le puisse, et regarde le chemin parcouru : peut-on former plus de paires ?

## Solution

**Les paires.** Formons des paires d'îles reliées par une ligne de bateau, deux paires n'ayant jamais d'île commune, de manière à avoir le **plus grand nombre de paires possible** (c'est possible, le nombre de paires est borné). Une île qui n'est dans aucune paire est dite *seule*. Il y a un nombre impair d'îles ($2009$), alors que les îles des paires sont en nombre pair : il reste donc au moins une île seule.

**La stratégie d'Olya.** Elle choisit une île seule $U$ comme point d'arrivée. Ensuite, chaque fois que Maxime va sur une île $X$, Olya va sur l'île partenaire de $X$ dans sa paire. Cette réponse est toujours possible, comme on le voit en deux temps.

- *Maxime ne va jamais sur une île seule.* Supposons que le voyage soit $U, P_1, Q_1, P_2, Q_2, \ldots, P_{k-1}, Q_{k-1}, Y$, où $P_i$ et $Q_i$ forment une paire, et $Y$ est une île seule où Maxime arrive. Deux îles consécutives de ce voyage sont reliées par un bateau. Remplaçons les $k - 1$ paires $(P_i, Q_i)$ par les $k$ paires $(U, P_1)$, $(Q_1, P_2)$, $\ldots$, $(Q_{k-1}, Y)$. Ces $k$ paires sont formées d'îles reliées, deux à deux sans île commune, et on a gagné une paire de plus : c'est impossible, puisqu'on avait pris le plus grand nombre de paires. Donc Maxime ne va que sur des îles qui font partie d'une paire.
- *L'île partenaire est libre.* Les îles déjà visitées sont $U$ et des paires complètes ($P_i$ avec $Q_i$). Donc l'île partenaire de $X$, qui est dans une paire pas encore commencée, n'a pas été visitée, et elle est reliée à $X$ par un bateau (c'est ce qui définit une paire).

**Conclusion.** À chaque tour, si Maxime peut jouer, Olya peut répondre. Comme le nombre d'îles est fini, le jeu s'arrête, et c'est Maxime qui ne peut plus jouer le premier. Olya gagne.
