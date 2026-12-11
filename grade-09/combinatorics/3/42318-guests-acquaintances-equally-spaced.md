---
id: "42318"
title: "Des invités dont les connaissances sont régulièrement espacées"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, connexite, raisonnement-par-l-absurde, ensembles]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 107849 ; Московская математическая олимпиада, 61-я, 1998, 8 класс, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=107849"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/107849.html"
---

## Statement

Plusieurs invités sont assis autour d'une table ronde (les chaises sont régulièrement réparties). Certains invités se connaissent ; « se connaître » est réciproque. Pour chaque invité, **lui-même et toutes ses connaissances** sont assis à intervalles réguliers autour de la table (deux personnes consécutives de cet ensemble sont toujours séparées par le même nombre de chaises ; cet intervalle peut varier d'un invité à l'autre). De plus, deux invités quelconques ont au moins une connaissance commune.

Montrer que tous les invités se connaissent deux à deux.

## Hints

1. Si quelqu'un a deux voisins de table (côte à côte) parmi lui-même et ses connaissances, que peut-on dire de l'intervalle régulier ?
2. Regardez deux invités voisins à table : s'ils ne se connaissent pas, qui est leur connaissance commune ?
3. Une fois qu'on a une personne qui connaît tout le monde, étendez de proche en proche.

## Solution

**Observation.** Si un invité $X$ a, parmi lui-même et ses connaissances, deux personnes assises côte à côte, alors l'intervalle régulier de $X$ est de $1$ chaise : toutes les chaises sont occupées par $X$ ou ses connaissances, donc **$X$ connaît tout le monde**.

**Il y a un invité qui connaît tout le monde.** Prenons deux invités $A$ et $B$ assis côte à côte.

- Si $A$ et $B$ se connaissent, alors $A$ (lui-même) et sa connaissance $B$ sont côte à côte : par l'observation, $A$ connaît tout le monde.
- Sinon, $A$ et $B$ ont une connaissance commune $C$. Les deux personnes $A$ et $B$ sont des connaissances de $C$ et sont côte à côte : par l'observation, $C$ connaît tout le monde.

**De proche en proche.** Soit $X$ un invité qui connaît tout le monde. Son voisin $Y$ connaît $X$ (puisque $X$ connaît tout le monde et que la connaissance est réciproque), et $X$ est assis à côté de $Y$ : par l'observation, $Y$ connaît tout le monde. De même le voisin de $Y$ connaît tout le monde, puis le suivant, etc. En faisant le tour de la table, on constate que **chaque invité connaît tous les autres**. $\blacksquare$
