---
id: "41448"
title: "Dix candidats et le nombre minimal de questions"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [denombrement, combinaisons, minimum, construction, reformulation]
adapted_from: null
see_also: ["41447"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35166"
  url: "https://problems.ru/view_problem_details_new.php?id=35166"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35166.html"
---

## Statement

Lors d'un entretien, dix personnes passent un test composé de plusieurs questions. On sait que, pour **n'importe quel groupe de cinq personnes**, chaque question a reçu une bonne réponse d'au moins l'une des cinq, mais que, pour **n'importe quel groupe de quatre personnes**, ce n'est pas le cas : une question au moins est restée sans bonne réponse.

Quel est le nombre minimal de questions possible ?

## Hints

1. Fixe un groupe de quatre personnes. Il existe une question à laquelle aucune des quatre n'a bien répondu. Combien de personnes au plus ont mal répondu à cette question ?
2. Montre que deux groupes de quatre différents ne peuvent pas avoir la même « question ratée ».
3. Pour la construction, associe une question à chaque groupe de quatre personnes.

## Solution

**Minoration.** Soit $T$ un groupe de quatre personnes. Par hypothèse, il existe une question $q_T$ qui n'a reçu aucune bonne réponse de $T$. Si cinq personnes ou plus avaient raté $q_T$, un groupe de cinq d'entre elles n'aurait répondu juste à aucune question, ce qui est exclu. Donc exactement les quatre personnes de $T$ ont raté $q_T$, et personne d'autre.

Ainsi, $T$ se retrouve à partir de $q_T$ : deux groupes différents $T \neq T'$ donnent deux questions différentes $q_T \neq q_{T'}$. Il y a donc au moins autant de questions que de groupes de quatre personnes :
$$\binom{10}{4} = \frac{10 \times 9 \times 8 \times 7}{24} = 210.$$

**Construction.** Prenons $210$ questions, une pour chaque groupe $T$ de quatre personnes, telle que les quatre personnes de $T$ ratent la question de $T$ et les six autres la réussissent. Alors :

- dans tout groupe de quatre personnes $T$, la question de $T$ n'a reçu aucune bonne réponse ;
- dans tout groupe de cinq personnes, chaque question est réussie par au moins une personne, car cinq personnes ne peuvent pas toutes appartenir à un groupe de quatre.

**Le nombre minimal de questions est $210$.**
