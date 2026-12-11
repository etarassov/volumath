---
id: "41226"
title: "Ranger les escaliers de quatre briques"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [partition, diagramme-de-young, ordre, sommes-partielles]
adapted_from: null
see_also: ["41224", "41225", "41227"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 61421 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 10, § 4, задача 10.70"
  url: "https://problems.ru/view_problem_details_new.php?id=61421"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/61421.html"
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

Dessiner tous les escaliers de $4$ briques et les ranger en une liste où chacun domine le suivant,
en commençant par $(4, 0, 0, 0)$ et en finissant par $(1, 1, 1, 1)$.

## Hints

1. Il y a $5$ escaliers de $4$ briques. Écris pour chacun la suite de ses sommes partielles : $a_1$, $a_1 + a_2$, $a_1 + a_2 + a_3$, $a_1 + a_2 + a_3 + a_4$.
2. Un escalier en domine un autre quand toutes ses sommes partielles sont au moins aussi grandes.

## Solution

Les escaliers de $4$ briques correspondent aux écritures $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ et
$1 + 1 + 1 + 1$. Calculons leurs sommes partielles :

| escalier | $a_1$ | $a_1 + a_2$ | $a_1 + a_2 + a_3$ | total |
|---|---|---|---|---|
| $(4, 0, 0, 0)$ | $4$ | $4$ | $4$ | $4$ |
| $(3, 1, 0, 0)$ | $3$ | $4$ | $4$ | $4$ |
| $(2, 2, 0, 0)$ | $2$ | $4$ | $4$ | $4$ |
| $(2, 1, 1, 0)$ | $2$ | $3$ | $4$ | $4$ |
| $(1, 1, 1, 1)$ | $1$ | $2$ | $3$ | $4$ |

Dans chaque colonne, les nombres ne font que diminuer en descendant (ou rester égaux). Chaque
escalier domine donc le suivant, et la liste cherchée est

$$(4, 0, 0, 0), \quad (3, 1, 0, 0), \quad (2, 2, 0, 0), \quad (2, 1, 1, 0), \quad (1, 1, 1, 1) .$$

Remarquons qu'on passe de chaque escalier au suivant en faisant « tomber » une seule brique d'une
rangée vers une rangée plus basse : la quatrième brique de la première rangée tombe sur la
deuxième rangée, puis la troisième brique de la première rangée tombe aussi sur la deuxième, etc.

Ici, deux escaliers quelconques de $4$ briques sont toujours comparables : l'un des deux domine
l'autre. Ce n'est plus vrai avec $6$ briques (voir l'exercice 41227).
