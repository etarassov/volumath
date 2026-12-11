---
id: "41512"
title: "Huit élèves et huit problèmes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 25
tags: [double-comptage, denombrement, paires, construction, majoration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 107802 ; журнал «Квант», 1996, № 3, задача М1547 (автор Токарев С.И.) ; Московская математическая олимпиада 1996, 8 класс, задача 6 ; Турнир городов, 17-й турнир (1995/96), весенний тур, основной вариант, 8-9 класс, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=107802"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/107802.html"
---

## Statement

Huit élèves ont cherché huit problèmes.

a) On sait que chaque problème a été résolu par exactement cinq élèves. Montrer qu'il existe deux élèves tels que chaque problème a été résolu par au moins l'un d'eux.

b) Montrer que si chaque problème a été résolu par exactement quatre élèves, il peut arriver qu'on ne puisse pas trouver deux tels élèves.

## Hints

1. a) Pour chaque problème, combien d'élèves ne l'ont pas résolu ? Combien de paires d'élèves ne l'ont pas résolu ?
2. a) Compter les couples (paire d'élèves, problème qu'aucun des deux n'a résolu), et comparer au nombre de paires d'élèves.
3. b) Numéroter les élèves de $0$ à $7$ et chercher une construction qui se déduit d'un problème à l'autre par décalage : le problème $j$ est résolu par les élèves $j$, $j+1$, $j+2$, $j+4$ (numéros modulo $8$).

## Solution

**a)** Disons qu'une paire d'élèves est *mauvaise* s'il existe un problème que ni l'un ni l'autre n'a résolu. On veut montrer qu'il existe une paire qui n'est pas mauvaise.

Chaque problème a été raté par $8 - 5 = 3$ élèves, donc par $3$ paires d'élèves exactement ($3$ élèves $A, B, C$ donnent les paires $AB$, $AC$, $BC$). Les $8$ problèmes donnent donc $8 \times 3 = 24$ couples (paire, problème raté par les deux). Il y a donc au plus $24$ paires mauvaises.

Mais il y a $8 \times 7 : 2 = 28$ paires d'élèves au total. Comme $28 > 24$, une paire n'est pas mauvaise : à elles deux, ces deux élèves ont résolu chaque problème.

**b)** Numérotons les élèves de $0$ à $7$ et donnons à chaque problème $j$ ($j = 0, \ldots, 7$) les résolveurs $j$, $j + 1$, $j + 2$ et $j + 4$, numéros pris modulo $8$ :

| Problème | Élèves qui l'ont résolu |
|---|---|
| $0$ | $0, 1, 2, 4$ |
| $1$ | $1, 2, 3, 5$ |
| $2$ | $2, 3, 4, 6$ |
| $3$ | $3, 4, 5, 7$ |
| $4$ | $4, 5, 6, 0$ |
| $5$ | $5, 6, 7, 1$ |
| $6$ | $6, 7, 0, 2$ |
| $7$ | $7, 0, 1, 3$ |

Chaque problème est résolu par quatre élèves. L'élève $s$ n'a pas résolu le problème $j$ exactement quand $s - j \in \{3, 5, 6, 7\}$ (modulo $8$). Prenons deux élèves $s$ et $s + d$, avec $d \in \{1, 2, 3, 4\}$ (par symétrie de la construction, on peut toujours les écrire ainsi) et cherchons un problème raté par les deux : il faut $s - j = u$ et $u + d$ dans $\{3, 5, 6, 7\}$.

- $d = 1$ : $u = 5$, $u + d = 6$.
- $d = 2$ : $u = 3$, $u + d = 5$.
- $d = 3$ : $u = 3$, $u + d = 6$.
- $d = 4$ : $u = 3$, $u + d = 7$.

Dans chaque cas, il existe un problème (celui de numéro $j = s - u$) que ni $s$ ni $s + d$ n'a résolu. Aucune paire d'élèves n'a donc résolu tous les problèmes.
