---
id: "42204"
title: "Chaque garçon a trois amies, chaque fille a cinq amis"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [double-comptage, graphe, amitie, divisibilite]
adapted_from: null
see_also: ["42201"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31083 ; книга Автор Иванов С.В. Название Математический кружок глава Номер 5 Название Графы задача Номер 15"
  url: "https://problems.ru/view_problem_details_new.php?id=31083"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31083.html"
---
## Statement

Dans une classe, il y a plus de $32$ et moins de $40$ élèves. Chaque garçon est ami avec exactement trois filles, et chaque fille est amie avec exactement cinq garçons.

Combien y a-t-il d'élèves dans la classe ?

## Hints

1. Compte les amitiés garçon-fille de deux façons : en partant des garçons, puis en partant des filles.
2. Si $g$ est le nombre de garçons et $f$ le nombre de filles, quelle relation obtiens-tu entre $g$ et $f$ ?
3. Quels sont les nombres $g$ et $f$ possibles ? Leur somme doit être comprise entre $33$ et $39$.

## Solution

Appelons $g$ le nombre de garçons et $f$ le nombre de filles, et comptons les amitiés entre un garçon et une fille.

- Chaque garçon a $3$ amies : il y a $3g$ amitiés.
- Chaque fille a $5$ amis : il y a $5f$ amitiés.

Les deux comptages donnent le même nombre : $3g = 5f$.

Comme $3g$ est un multiple de $5$ et que $3$ et $5$ n'ont aucun diviseur commun, $g$ est un multiple de $5$ : $g = 5k$. Alors $15k = 5f$, donc $f = 3k$. Le nombre d'élèves est
$$g + f = 5k + 3k = 8k.$$

C'est un multiple de $8$. Or les multiples de $8$ sont $\ldots, 32, 40, \ldots$ et aucun n'est strictement compris entre $32$ et $40$.

**Conclusion.** Aucun nombre d'élèves ne convient : une telle classe n'existe pas.
