---
id: "41335"
title: "Dix tomes et des échanges à longue distance"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [permutations, echanges, algorithme, construction]
adapted_from: null
see_also: ["41326"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65080 ; Олимпиада имени Леонарда Эйлера (для 8 классов), № 2 (2010), задача 5 (автор Храмцов Д.)"
  url: "https://problems.ru/view_problem_details_new.php?id=65080"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65080.html"
---

## Statement

Sur une étagère, dix tomes d'une encyclopédie, numérotés de $1$ à $10$, sont rangés dans un ordre
quelconque. On a le droit d'échanger deux tomes quand il y en a **au moins quatre autres** entre eux.

Peut-on toujours, avec de tels échanges, ranger les tomes dans l'ordre croissant des numéros ?

## Hints

1. Numérote les places de $1$ à $10$. Quels échanges de places sont permis ?
2. Les deux places des extrémités ($1$ et $10$) peuvent s'échanger entre elles. Montre que de toute place,
   l'une au moins des deux extrémités est « assez loin ».
3. Utilise les extrémités comme relais pour envoyer chaque tome à sa place, un par un, sans défaire les
   tomes déjà bien placés.

## Solution

**Les échanges permis.** Numérotons les places de $1$ à $10$. On peut échanger les tomes des places
$i$ et $j$ lorsqu'il y a au moins $4$ places entre elles, c'est-à-dire lorsque $|i - j| \ge 5$.

**Les extrémités sont des relais.** La place $1$ et la place $10$ peuvent s'échanger ($|1-10| = 9$).
De plus, toute place $t$ est éloignée d'au moins une des deux extrémités : si $t \ge 6$, on peut
l'échanger avec la place $1$ ; si $t \le 5$, avec la place $10$. Ainsi un tome qui se trouve sur
une place quelconque peut aller en une opération sur l'une des extrémités.

**Un tome à sa place, sans toucher aux autres.** Le tome numéro $q$ doit finir à la place $q$.
Pour $q$ allant de $2$ à $9$, dans cet ordre, amenons le tome $q$ sur la place $q$ de la façon suivante.
Supposons les tomes $2, \ldots, q-1$ déjà à leur place. Le tome $q$ est sur une place $p$ qui n'est pas
l'une de leurs places (si $p = q$, il n'y a rien à faire).

1. Si le tome $q$ est sur une extrémité, on pose $e = p$. Sinon, on l'échange avec une extrémité $e$
   éloignée d'au moins $5$ de la place $p$ (elle existe, voir plus haut).
2. Il faut ensuite aller de $e$ à la place $q$. Si $e$ est à distance au moins $5$ de $q$, on échange
   directement. Sinon, c'est que $q$ est proche de $e$, donc loin de l'autre extrémité $e'$ : on échange
   d'abord $e$ et $e'$, puis $e'$ avec la place $q$.

Ces échanges ne touchent que les places $p$, $e$, $e'$ et $q$. Aucune ne contient un tome déjà bien
rangé : les tomes $2, \ldots, q-1$ sont sur les places $2, \ldots, q-1$, alors que la place $p$ contient
le tome $q$, que la place $q$ est une place pas encore rangée, et que les extrémités $1$ et $10$ ne sont
pas dans $\{2, \ldots, q-1\}$. Après ces échanges, le tome $q$ est à sa place, et les tomes $2$ à $q-1$
n'ont pas bougé.

**La fin.** Quand les tomes $2$ à $9$ sont à leur place, les tomes $1$ et $10$ sont sur les places $1$
et $10$, éventuellement échangés. On les échange alors une dernière fois si nécessaire.

**Conclusion.** Oui, on peut toujours ranger les tomes dans l'ordre.
