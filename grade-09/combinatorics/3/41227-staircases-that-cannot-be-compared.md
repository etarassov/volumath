---
id: "41227"
title: "Des escaliers qu'on ne peut pas comparer"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [partition, diagramme-de-young, ordre, sommes-partielles, enumeration]
adapted_from: null
see_also: ["41224", "41225", "41226"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61422 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 10, § 4, задача 10.71"
  url: "https://problems.ru/view_problem_details_new.php?id=61422"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61422.html"
---

## Statement

On représente l'écriture d'un entier $s$ comme somme d'entiers strictement positifs, rangés du
plus grand au plus petit, par un **escalier** de $s$ briques : une rangée par terme, la plus longue
en haut. On complète par des zéros pour que deux escaliers aient autant de termes : ainsi
$4 = 2 + 1 + 1$ devient $(2, 1, 1, 0)$.

On dit que l'escalier $(a_1, a_2, \ldots)$ **domine** l'escalier $(b_1, b_2, \ldots)$ (de même total) si

$$a_1 \geq b_1, \qquad a_1 + a_2 \geq b_1 + b_2, \qquad a_1 + a_2 + a_3 \geq b_1 + b_2 + b_3, \qquad \ldots$$

c'est-à-dire si chaque groupe de rangées du haut contient au moins autant de briques dans le
premier escalier que dans le second.

Deux escaliers sont **incomparables** si aucun des deux ne domine l'autre.

1. Les escaliers $(4, 1, 1)$ et $(3, 3, 0)$ sont incomparables. Vérifier-le. Existe-t-il d'autres
   paires d'escaliers incomparables de $6$ briques ?
2. Trouver toutes les paires d'escaliers incomparables de $7$ briques.

## Hints

1. Écris pour chaque escalier la suite de ses sommes partielles. Deux escaliers sont incomparables quand l'un est devant au début, et l'autre plus loin.
2. Il y a $11$ escaliers de $6$ briques et $15$ de $7$ briques. Range-les en tableau avec leurs sommes partielles.
3. Un escalier dont la première rangée est la plus longue ne peut pas être dominé par un escalier dont la première rangée est plus courte. Il suffit donc de comparer chaque escalier avec ceux qui ont une première rangée plus courte ou égale.

## Solution

On compare les suites des sommes partielles $S_1 = a_1$, $S_2 = a_1 + a_2$, $S_3 = a_1 + a_2 + a_3$, …
Un escalier $a$ domine $b$ lorsque $S_j(a) \geq S_j(b)$ pour tout $j$.

**Vérification de l'exemple.** Pour $(4, 1, 1)$ les sommes partielles sont $4, 5, 6$ ; pour
$(3, 3, 0)$ ce sont $3, 6, 6$. Le premier est devant au premier rang ($4 > 3$), le second au
deuxième rang ($6 > 5$) : aucun ne domine l'autre.

**1. Six briques.** Les $11$ escaliers et leurs sommes partielles sont :

| escalier | sommes partielles |
|---|---|
| $6$ | $6, 6, 6, 6, 6, 6$ |
| $5, 1$ | $5, 6, 6, 6, 6, 6$ |
| $4, 2$ | $4, 6, 6, 6, 6, 6$ |
| $4, 1, 1$ | $4, 5, 6, 6, 6, 6$ |
| $3, 3$ | $3, 6, 6, 6, 6, 6$ |
| $3, 2, 1$ | $3, 5, 6, 6, 6, 6$ |
| $3, 1, 1, 1$ | $3, 4, 5, 6, 6, 6$ |
| $2, 2, 2$ | $2, 4, 6, 6, 6, 6$ |
| $2, 2, 1, 1$ | $2, 4, 5, 6, 6, 6$ |
| $2, 1, 1, 1, 1$ | $2, 3, 4, 5, 6, 6$ |
| $1, 1, 1, 1, 1, 1$ | $1, 2, 3, 4, 5, 6$ |

En comparant les lignes deux à deux, on trouve que deux paires seulement sont incomparables :

- $(4, 1, 1)$ et $(3, 3)$ : $4 > 3$ mais $5 < 6$ ;
- $(3, 1, 1, 1)$ et $(2, 2, 2)$ : $3 > 2$ mais $5 < 6$ au troisième rang.

Toutes les autres paires sont comparables. Par exemple $(4, 1, 1)$ domine $(3, 2, 1)$
($4 \geq 3$, $5 \geq 5$, $6 \geq 6$), et $(3, 3)$ domine aussi $(3, 2, 1)$.

**Il y a donc une seule autre paire : $(3, 1, 1, 1)$ et $(2, 2, 2)$.**

**2. Sept briques.** On dresse le même tableau pour les $15$ escaliers de $7$ briques :

| escalier | sommes partielles |
|---|---|
| $7$ | $7, 7, 7, \ldots$ |
| $6, 1$ | $6, 7, 7, \ldots$ |
| $5, 2$ | $5, 7, 7, \ldots$ |
| $5, 1, 1$ | $5, 6, 7, \ldots$ |
| $4, 3$ | $4, 7, 7, \ldots$ |
| $4, 2, 1$ | $4, 6, 7, \ldots$ |
| $4, 1, 1, 1$ | $4, 5, 6, 7, \ldots$ |
| $3, 3, 1$ | $3, 6, 7, \ldots$ |
| $3, 2, 2$ | $3, 5, 7, \ldots$ |
| $3, 2, 1, 1$ | $3, 5, 6, 7, \ldots$ |
| $3, 1, 1, 1, 1$ | $3, 4, 5, 6, 7, \ldots$ |
| $2, 2, 2, 1$ | $2, 4, 6, 7, \ldots$ |
| $2, 2, 1, 1, 1$ | $2, 4, 5, 6, 7, \ldots$ |
| $2, 1, 1, 1, 1, 1$ | $2, 3, 4, 5, 6, 7, \ldots$ |
| $1, 1, 1, 1, 1, 1, 1$ | $1, 2, 3, 4, 5, 6, 7$ |

Les paires incomparables sont exactement :

- $(5, 1, 1)$ et $(4, 3)$ : $5 > 4$ mais $6 < 7$ ;
- $(4, 1, 1, 1)$ et $(3, 3, 1)$ : $4 > 3$ mais $5 < 6$ ;
- $(4, 1, 1, 1)$ et $(3, 2, 2)$ : $4 > 3$ mais $6 < 7$ au troisième rang ;
- $(3, 1, 1, 1, 1)$ et $(2, 2, 2, 1)$ : $3 > 2$ mais $5 < 6$ au troisième rang.

**Il y a $4$ paires incomparables de $7$ briques.**

## Going further

Pourquoi deux escaliers de $5$ briques au plus sont-ils toujours comparables ?
