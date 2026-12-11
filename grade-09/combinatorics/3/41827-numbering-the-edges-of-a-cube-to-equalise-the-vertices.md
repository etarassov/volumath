---
id: "41827"
title: "Numéroter les arêtes du cube pour égaliser les sommets"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [parite, double-comptage, cube, construction, graphe, somme]
adapted_from: null
see_also: ["0713", "41901", "41917"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32006 ; Турнир им. Ломоносова, 1978 (1-й), задача 1"
  url: "https://problems.ru/view_problem_details_new.php?id=32006"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/32006.html"
---

## Statement

a) Peut-on écrire sur les $12$ arêtes d'un cube les nombres entiers de $1$ à $12$, un par arête, de façon que, pour chacun des huit sommets, la somme des trois nombres écrits sur les arêtes qui y aboutissent soit la même pour tous les sommets ?

b) Même question avec les douze nombres $-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6$.

## Hints

1. a) Si la somme commune est $x$, que vaut la somme des huit sommes ?
2. a) Chaque arête a deux extrémités : combien de fois est-elle comptée dans la somme des huit sommes ?
3. b) Que vaut la somme de tous les nombres ? Quelle doit donc être la somme commune ? Cherche un placement où les trois nombres de chaque sommet ont pour somme $0$.

## Solution

**a) Non.** Supposons que ce soit possible, avec la même somme $x$ en chaque sommet. La somme des huit sommes est $8x$. Mais chaque arête a deux extrémités : son nombre est compté **deux fois**. Cette somme est donc le double de la somme de tous les nombres :
$$8x = 2 \times (1 + 2 + \cdots + 12) = 2 \times 78 = 156,$$
d'où $x = 19{,}5$ qui n'est pas un entier : contradiction.

**b) Oui.** Dans ce cas la somme de tous les nombres est $0$, donc il faut une somme commune égale à $0$. Voici un placement qui convient (les sommets du cube sont nommés comme sur la figure : $ABCD$ en bas, $EFGH$ en haut, $E$ au-dessus de $A$, $F$ au-dessus de $B$, etc.) :

![Un cube dont les arêtes portent les nombres −6, −5, −4, −3, −2, −1, 1, 2, 3, 4, 5 et 6](41827-figure-1.svg)

$$AB = 5,\ AD = 1,\ AE = -6,\ BC = -2,\ BF = -3,\ CD = -4,$$
$$CG = 6,\ DH = 3,\ EF = 4,\ EH = 2,\ FG = -1,\ GH = -5.$$

Vérification, sommet par sommet :
$$A : 5 + 1 - 6 = 0, \quad B : 5 - 2 - 3 = 0, \quad C : -2 - 4 + 6 = 0, \quad D : 1 - 4 + 3 = 0,$$
$$E : -6 + 4 + 2 = 0, \quad F : -3 + 4 - 1 = 0, \quad G : 6 - 1 - 5 = 0, \quad H : 3 + 2 - 5 = 0.$$
Chaque nombre est bien utilisé une fois.
