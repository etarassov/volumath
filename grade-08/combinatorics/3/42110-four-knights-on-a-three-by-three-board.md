---
id: "42110"
title: "Quatre cavaliers sur un échiquier de 3 cases sur 3"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, echiquier, cavalier, invariant]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35514 ; web-сайт problems.ru (источник не указан)"
  url: "https://problems.ru/view_problem_details_new.php?id=35514"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35514.html"
---

## Statement

Sur un échiquier de $3$ cases sur $3$, quatre cavaliers sont placés dans les quatre coins : deux cavaliers blancs dans deux coins voisins (qui ont un côté de l'échiquier en commun) et deux cavaliers noirs dans les deux autres coins.

Les cavaliers se déplacent comme aux échecs, un seul à la fois, et ne peuvent aller que sur une case libre. Peut-on, en jouant un certain nombre de coups, replacer les quatre cavaliers dans les quatre coins de façon que deux coins voisins soient toujours occupés par des cavaliers de couleurs différentes ?

## Hints

1. Notez pour chaque case les cases où un cavalier peut aller depuis elle. Que remarquez-vous sur la case centrale ? Sur les autres cases ?
2. Dessinez les huit cases extérieures sur un cercle, en reliant deux cases quand un cavalier peut aller de l'une à l'autre.
3. Les cavaliers peuvent-ils se dépasser sur ce cercle ?

## Solution

Notons les cases par une lettre (colonne $a$, $b$ ou $c$) et un chiffre (ligne $1$, $2$ ou $3$). Voici où un cavalier peut aller depuis chaque case :

| case | cases accessibles |
|---|---|
| $a1$ | $b3$, $c2$ |
| $b1$ | $a3$, $c3$ |
| $c1$ | $a2$, $b3$ |
| $a2$ | $c1$, $c3$ |
| $b2$ | aucune |
| $c2$ | $a1$, $a3$ |
| $a3$ | $b1$, $c2$ |
| $b3$ | $a1$, $c1$ |
| $c3$ | $a2$, $b1$ |

La case centrale $b2$ est inaccessible : aucun cavalier ne peut y aller ni en partir. Chacune des huit autres cases a **exactement deux** cases accessibles, et en suivant ces liaisons on trouve un seul grand cercle :

$$a1 \to b3 \to c1 \to a2 \to c3 \to b1 \to a3 \to c2 \to a1 .$$

Les quatre cavaliers se déplacent donc sur ce cercle de huit cases, et à chaque coup un cavalier avance sur une case voisine **du cercle**. Deux cavaliers ne peuvent jamais se dépasser, puisqu'ils ne peuvent pas passer sur une case occupée. L'**ordre** dans lequel on rencontre les couleurs quand on fait le tour du cercle ne change donc jamais.

Au départ, les coins sont $a1$, $c1$, $c3$, $a3$ : ce sont (dans cet ordre) les cases $1$, $3$, $5$, $7$ du cercle, et les quatre cavaliers sont dans cet ordre de couleur : blanc, blanc, noir, noir. Cet ordre cyclique ne peut pas devenir blanc, noir, blanc, noir.

Or, dans une position où les quatre cavaliers sont dans les coins et où deux coins voisins ont toujours des couleurs différentes, les couleurs alternent quand on fait le tour des coins, donc aussi le long du cercle : blanc, noir, blanc, noir. Cette position n'est jamais atteinte.

**Non, ce n'est pas possible.**
