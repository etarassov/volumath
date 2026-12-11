---
id: "41224"
title: "Les escaliers de briques de 4 à 7 briques"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 20
tags: [denombrement, partition, diagramme-de-young, enumeration]
adapted_from: null
see_also: ["41226", "41227", "41263", "41228"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61419 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 10, § 4, задача 10.68"
  url: "https://problems.ru/view_problem_details_new.php?id=61419"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61419.html"
---

## Statement

On écrit un entier comme une somme d'entiers strictement positifs **sans tenir compte de
l'ordre** : $4 = 3 + 1$ et $4 = 1 + 3$ sont la même écriture. Pour ne pas compter deux fois la
même, on range toujours les termes du plus grand au plus petit.

On peut dessiner chaque écriture comme un « escalier » de briques : une rangée par terme, la plus
longue en haut, toutes alignées à gauche. Par exemple $4 = 2 + 1 + 1$ se dessine ainsi :

![L'escalier de l'écriture 4 = 2 + 1 + 1 : une rangée de deux briques, puis deux rangées d'une brique](41224-figure-1.svg)

Combien d'écritures différentes (ou d'escaliers différents) ont

1. $4$ briques ?
2. $5$ briques ?
3. $6$ briques ?
4. $7$ briques ?

## Hints

1. Pour ne rien oublier, classe les écritures selon leur plus grand terme : d'abord celles qui commencent par $7$, puis par $6$, etc.
2. Une fois le premier terme fixé, ce qui reste est une écriture d'un nombre plus petit, dont tous les termes sont au plus égaux au premier.

## Solution

On classe les écritures par terme le plus grand, en écrivant toujours les termes dans l'ordre
décroissant.

**1. Quatre briques.**

$$4, \quad 3 + 1, \quad 2 + 2, \quad 2 + 1 + 1, \quad 1 + 1 + 1 + 1 .$$

Il y en a $5$.

**2. Cinq briques.**

$$5, \quad 4 + 1, \quad 3 + 2, \quad 3 + 1 + 1, \quad 2 + 2 + 1, \quad 2 + 1 + 1 + 1, \quad 1 + 1 + 1 + 1 + 1 .$$

Il y en a $7$.

**3. Six briques.**

- plus grand terme $6$ : $6$ ;
- plus grand terme $5$ : $5 + 1$ ;
- plus grand terme $4$ : $4 + 2$, $4 + 1 + 1$ ;
- plus grand terme $3$ : $3 + 3$, $3 + 2 + 1$, $3 + 1 + 1 + 1$ ;
- plus grand terme $2$ : $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$ ;
- plus grand terme $1$ : $1 + 1 + 1 + 1 + 1 + 1$.

Il y en a $1 + 1 + 2 + 3 + 3 + 1 = 11$.

**4. Sept briques.**

- $7$ ;
- $6 + 1$ ;
- $5 + 2$, $5 + 1 + 1$ ;
- $4 + 3$, $4 + 2 + 1$, $4 + 1 + 1 + 1$ ;
- $3 + 3 + 1$, $3 + 2 + 2$, $3 + 2 + 1 + 1$, $3 + 1 + 1 + 1 + 1$ ;
- $2 + 2 + 2 + 1$, $2 + 2 + 1 + 1 + 1$, $2 + 1 + 1 + 1 + 1 + 1$ ;
- $1 + 1 + 1 + 1 + 1 + 1 + 1$.

Il y en a $1 + 1 + 2 + 3 + 4 + 3 + 1 = 15$.

**Réponses : $5$, $7$, $11$ et $15$ escaliers.**

## Going further

Combien y a-t-il d'escaliers de $8$ briques ? (On en trouve $22$.) Remarque aussi qu'en lisant un
escalier par colonnes au lieu de lignes, on obtient un autre escalier : $3 + 1$ devient
$2 + 1 + 1$. Quels escaliers de $6$ briques sont leur propre « reflet » ?
