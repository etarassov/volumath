---
id: "42102"
title: "Voyages gratuits pour ceux qui amènent quatre amis"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [graphe, arbre, double-comptage, denombrement]
adapted_from: null
see_also: ["42101", "42103"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 116875 ; Окружная олимпиада (Москва), 2012, 11 класс, задача 11.2"
  url: "https://problems.ru/view_problem_details_new.php?id=116875"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/116875.html"
---

## Statement

Une agence de voyages lance cette offre : « Achetez un voyage, amenez quatre amis qui achètent aussi un voyage, et le vôtre vous est remboursé ».

Pendant l'offre, $13$ clients sont venus de leur propre initiative, et tous les autres ont été amenés par un ami. Certains clients ont amené exactement quatre nouveaux clients, et les $100$ autres n'ont amené personne.

Combien de touristes ont voyagé gratuitement ?

## Hints

1. Appelez $x$ le nombre de clients qui ont amené quatre amis : ce sont eux qui voyagent gratuitement.
2. Comptez de deux façons le nombre total de clients : d'abord par ce que chacun a fait (il a amené quatre amis, ou personne), puis par la façon dont chacun est arrivé (de lui-même, ou amené par un ami).

## Solution

Soit $x$ le nombre de clients qui ont amené quatre amis : ce sont exactement ceux qui voyagent gratuitement. Comptons le nombre total de clients de deux façons.

**Selon ce que chaque client a fait.** Il y a $x$ clients qui ont amené quatre amis et $100$ qui n'ont amené personne. Il y a donc $x + 100$ clients.

**Selon la façon dont chaque client est arrivé.** Il y a $13$ clients venus seuls. Tous les autres ont été amenés par un client qui a amené quatre amis, et chacun de ces $x$ clients en a amené $4$ : cela fait $4x$ clients amenés. Il y a donc $13 + 4x$ clients.

Les deux comptes donnent le même nombre :

$$x + 100 = 13 + 4x, \qquad \text{donc} \qquad 3x = 87, \qquad x = 29 .$$

*Contrôle.* Il y a $29 + 100 = 129$ clients, et $13 + 4 \times 29 = 129$ aussi.

**$29$ touristes ont voyagé gratuitement.**

## Going further

Reliez chaque client à ceux qu'il a amenés : on obtient un dessin fait de plusieurs arbres, un par client venu seul. Dans chaque arbre, il y a un trait de moins que de points. Retrouvez l'équation ci-dessus avec ce principe.
