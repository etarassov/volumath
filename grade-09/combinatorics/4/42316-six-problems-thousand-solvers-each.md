---
id: "42316"
title: "Six problèmes, mille réussites chacun"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [ensembles, minimum, double-comptage, principe-des-tiroirs, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98500 ; Турнир городов, 22-й, 2000/2001, осенний тур, основной вариант, 8-9 класс, задача 6 (Автор: Женодаров Р.Г.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98500"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98500.html"
---

## Statement

Lors du tour de printemps d'un concours, on propose six problèmes aux lycéens d'un pays. **Chaque problème est résolu par exactement $1000$ élèves**, mais **deux élèves quelconques n'ont jamais résolu, à eux deux, les six problèmes** : il y a toujours au moins un problème que ni l'un ni l'autre n'a résolu.

Quel est le plus petit nombre possible de lycéens ayant participé au concours ?

## Hints

1. Un élève peut-il avoir résolu cinq problèmes ? Quatre ?
2. Si un élève en a résolu quatre, que peut-on dire des deux problèmes qu'il n'a pas résolus ?
3. Si personne n'a résolu plus de trois problèmes, comptez le nombre total de réussites, qui est $6 \times 1000$.
4. Pour la construction, formez quatre groupes d'élèves qui résolvent chacun trois problèmes, de façon que chaque problème soit résolu par deux groupes.

## Solution

**Réponse : $2000$ élèves.**

**Il y en a au moins $2000$.** Chaque problème a été résolu par quelqu'un.

- Personne n'a résolu au moins cinq problèmes : si un élève $X$ en avait résolu cinq (ou six), il manquerait au plus un problème, qui a été résolu par un élève $Y$ ; à eux deux, $X$ et $Y$ auraient résolu tous les problèmes.
- Supposons qu'un élève $X$ ait résolu exactement quatre problèmes et laissé de côté les problèmes $5$ et $6$. Aucun élève n'a résolu à la fois $5$ et $6$ (il formerait avec $X$ une paire qui résout tout). Les $1000$ élèves qui ont résolu le problème $5$ et les $1000$ qui ont résolu le problème $6$ sont donc des élèves différents. De plus, $X$ n'est dans aucun de ces deux groupes. Il y a donc au moins $1000 + 1000 + 1 = 2001$ élèves.
- Sinon, chaque élève a résolu au plus $3$ problèmes. Il y a $6 \times 1000 = 6000$ réussites en tout (problème, élève), donc au moins $6000 / 3 = 2000$ élèves.

Dans tous les cas, il y a au moins $2000$ élèves.

**$2000$ élèves suffisent.** Faisons quatre groupes de $500$ élèves. Les élèves du premier groupe résolvent les problèmes $1, 2, 3$ ; ceux du deuxième $3, 4, 5$ ; ceux du troisième $1, 5, 6$ ; ceux du quatrième $2, 4, 6$. Chaque problème apparaît dans exactement deux groupes, donc il est résolu par $2 \times 500 = 1000$ élèves. Deux élèves du même groupe résolvent à eux deux seulement trois problèmes. Deux élèves de groupes différents résolvent à eux deux au plus cinq problèmes : on vérifie que la réunion de deux des quatre ensembles ne contient jamais les six problèmes. Ainsi aucune paire ne résout tout.
