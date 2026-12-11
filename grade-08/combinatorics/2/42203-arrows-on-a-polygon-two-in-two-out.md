---
id: "42203"
title: "Flèches sur les côtés d'un polygone"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 12
tags: [graphe, double-comptage, graphe-oriente, polygone, degre]
adapted_from: null
see_also: ["42201"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35501 ; источник не указан на странице задачи"
  url: "https://problems.ru/view_problem_details_new.php?id=35501"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35501.html"
---
## Statement

On dessine une flèche sur chaque côté d'un polygone (chaque flèche va d'un sommet vers un sommet voisin).

Montrer que le nombre de sommets dans lesquels arrivent **deux** flèches est égal au nombre de sommets d'où partent **deux** flèches.

## Hints

1. Chaque sommet touche exactement deux côtés, donc deux flèches. Il y a trois sortes de sommets : deux flèches qui arrivent, deux qui partent, ou une qui arrive et une qui part.
2. Appelle $n$ le nombre de côtés. Combien y a-t-il de flèches en tout ? Chacune arrive dans un sommet et un seul.
3. Compte de deux façons les flèches : par leur pointe d'arrivée, puis par leur départ. Appelle $a$, $b$ et $c$ le nombre de sommets de chacune des trois sortes.

## Solution

Notons $n$ le nombre de côtés ; le polygone a aussi $n$ sommets, et il y a $n$ flèches. Chaque sommet touche exactement deux flèches. Il y a donc trois sortes de sommets :

- $a$ sommets où **deux** flèches arrivent,
- $b$ sommets d'où **deux** flèches partent,
- $c$ sommets où **une** flèche arrive et **une** part.

On veut montrer que $a = b$. Comme chaque sommet est d'une des trois sortes, $a + b + c = n$.

**Comptons les flèches par leur arrivée.** Chaque flèche arrive dans un seul sommet. Les sommets de la première sorte reçoivent $2$ flèches chacun, ceux de la troisième sorte une seule, ceux de la deuxième aucune :
$$2a + c = n.$$

**Comptons les flèches par leur départ.** Chaque flèche part d'un seul sommet : $2b + c = n$.

En comparant les deux égalités, $2a + c = 2b + c$, donc $a = b$.
